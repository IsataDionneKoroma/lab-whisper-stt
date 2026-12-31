
import os
import json
import math
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI, OpenAIError

# Load API key securely
load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    raise SystemExit("Error: OPENAI_API_KEY is missing.")

# Define paths
output_dir = Path("outputs")
metadata_path = output_dir / "chunk_metadata.json"

# Load and validate chunk metadata
try:
    chunks = json.loads(
        metadata_path.read_text(encoding="utf-8")
    )
except (OSError, ValueError):
    raise SystemExit("Error: Cannot read chunk metadata.")

if not isinstance(chunks, list) or not chunks:
    raise SystemExit("Error: Invalid chunk metadata.")

# Validate all chunks before making API calls
for chunk in chunks:
    try:
        path = Path(chunk["file"])
        offset = float(chunk["start_seconds"])
        duration = float(chunk["duration_seconds"])
        chunk["chunk_id"]
    except (KeyError, TypeError, ValueError):
        raise SystemExit("Error: Invalid chunk record.")

    if not math.isfinite(offset) or offset < 0:
        raise SystemExit("Error: Invalid timestamp offset.")

    if not math.isfinite(duration) or duration <= 0:
        raise SystemExit("Error: Invalid chunk duration.")

    if not path.is_file():
        raise SystemExit(f"Error: Missing file {path}")

    if not 0 < path.stat().st_size < 25_000_000:
        raise SystemExit(f"Error: Invalid file size {path}")

# Initialize OpenAI client
client = OpenAI(
    api_key=api_key,
    timeout=60.0,
    max_retries=2
)

all_segments = []
raw_responses = []

# Transcribe each audio chunk
for chunk in chunks:
    chunk_id = chunk["chunk_id"]
    audio_path = Path(chunk["file"])
    offset = float(chunk["start_seconds"])

    print(f"Transcribing chunk {chunk_id}...")

    try:
        with audio_path.open("rb") as audio_file:
            transcript = client.audio.transcriptions.create(
                model="whisper-1",
                file=audio_file,
                response_format="verbose_json",
                timestamp_granularities=["segment"]
            )
    except OpenAIError as error:
        raise SystemExit(
            f"Chunk {chunk_id} failed: "
            f"{type(error).__name__}"
        )

    segments = getattr(transcript, "segments", None)

    if not segments:
        raise SystemExit(
            f"Error: No segments in chunk {chunk_id}."
        )

    raw_responses.append({
        "chunk_id": chunk_id,
        "response": transcript.model_dump(mode="json")
    })

    # Convert local timestamps to global timestamps
    for segment in segments:
        start = float(segment.start)
        end = float(segment.end)
        text = segment.text

        if (
            not math.isfinite(start)
            or not math.isfinite(end)
            or not 0 <= start <= end
            or end > float(chunk["duration_seconds"]) + 0.1
            or not isinstance(text, str)
            or not text.strip()
        ):
            raise SystemExit("Error: Invalid segment.")

        record = {
            "chunk_id": chunk_id,
            "start_seconds": round(offset + start, 3),
            "end_seconds": round(offset + end, 3),
            "text": text.strip()
        }

        all_segments.append(record)

        print(
            f"[{record['start_seconds']:.2f}s - "
            f"{record['end_seconds']:.2f}s] "
            f"{record['text']}"
        )

# Save raw API responses
(output_dir / "timestamped_raw_responses.json").write_text(
    json.dumps(raw_responses, indent=2, ensure_ascii=False),
    encoding="utf-8"
)

# Save validated timestamped segments
(output_dir / "timestamped_segments.json").write_text(
    json.dumps(all_segments, indent=2, ensure_ascii=False),
    encoding="utf-8"
)

print("Timestamped transcription successful!")
print(f"Total segments: {len(all_segments)}")
print("Results saved in outputs/")
