import json
from pathlib import Path
from pydub import AudioSegment

# Define input and output paths
audio_path = Path("audio/TX048clip.mp3")
chunk_dir = Path("chunks")
output_dir = Path("outputs")

# Define chunk duration in milliseconds
chunk_duration_ms = 30_000

# Validate input
if not audio_path.is_file():
    raise SystemExit("Error: Audio file not found.")

if audio_path.stat().st_size == 0:
    raise SystemExit("Error: Audio file is empty.")

# Load audio
try:
    audio = AudioSegment.from_mp3(audio_path)
except Exception as error:
    raise SystemExit(
        f"Audio loading failed: {type(error).__name__}"
    )

if len(audio) == 0:
    raise SystemExit("Error: Audio has no duration.")

# Prepare directories
chunk_dir.mkdir(exist_ok=True)
output_dir.mkdir(exist_ok=True)

# Split audio into chunks
chunk_metadata = []

for index, start_ms in enumerate(
    range(0, len(audio), chunk_duration_ms),
    start=1
):
    end_ms = min(
        start_ms + chunk_duration_ms,
        len(audio)
    )

    chunk = audio[start_ms:end_ms]

    chunk_path = chunk_dir / f"chunk_{index:03d}.wav"

    chunk.export(chunk_path, format="wav")

    # Validate generated chunk
    if not 0 < chunk_path.stat().st_size < 25_000_000:
        raise SystemExit("Error: Invalid chunk size.")

    # Preserve timestamps for Step 7
    chunk_metadata.append({
        "chunk_id": index,
        "file": str(chunk_path),
        "start_seconds": start_ms / 1000,
        "end_seconds": end_ms / 1000,
        "duration_seconds": len(chunk) / 1000
    })

    print(
        f"Chunk {index}: "
        f"{start_ms / 1000:.3f}s - "
        f"{end_ms / 1000:.3f}s"
    )

# Save chunk metadata
metadata_path = output_dir / "chunk_metadata.json"

metadata_path.write_text(
    json.dumps(chunk_metadata, indent=2),
    encoding="utf-8"
)

print(f"Total chunks: {len(chunk_metadata)}")
print("Audio chunking successful!")
print(f"Metadata saved to {metadata_path}")