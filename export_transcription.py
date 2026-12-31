
import json
import math
from pathlib import Path

# Define input and output paths
output_dir = Path("outputs")
input_path = output_dir / "timestamped_segments.json"

# Validate input file
if not input_path.is_file():
    raise SystemExit("Error: Timestamped segments file not found.")

try:
    segments = json.loads(input_path.read_text(encoding="utf-8"))
except (OSError, json.JSONDecodeError):
    raise SystemExit("Error: Unable to read timestamped segments.")

if not isinstance(segments, list) or not segments:
    raise SystemExit("Error: No valid segments found.")

# Convert seconds into formatted timestamps
def format_timestamp(seconds, separator=","):
    milliseconds = round(seconds * 1000)
    hours, remainder = divmod(milliseconds, 3600000)
    minutes, remainder = divmod(remainder, 60000)
    secs, millis = divmod(remainder, 1000)

    return (
        f"{hours:02d}:{minutes:02d}:{secs:02d}"
        f"{separator}{millis:03d}"
    )


# Prepare export content
text_lines = []
srt_lines = []
previous_end = 0

for index, segment in enumerate(segments, start=1):

    if not isinstance(segment, dict):
        raise SystemExit(f"Error: Invalid segment {index}.")

    start = segment.get("start_seconds")
    end = segment.get("end_seconds")
    text = segment.get("text")

    if (
        type(start) not in (int, float)
        or type(end) not in (int, float)
        or not math.isfinite(start)
        or not math.isfinite(end)
        or start < previous_end
        or end <= start
        or not isinstance(text, str)
        or not text.strip()
    ):
        raise SystemExit(f"Error: Invalid segment {index}.")

    previous_end = end
    text = text.strip()

    # Human-readable text format
    text_lines.append(
        f"[{format_timestamp(start, '.')} - "
        f"{format_timestamp(end, '.')}] {text}"
    )

    # SRT subtitle format
    srt_lines.append(
        f"{index}\n"
        f"{format_timestamp(start)} --> "
        f"{format_timestamp(end)}\n"
        f"{text}\n"
    )

# Export TXT
(output_dir / "final_transcription.txt").write_text(
    "\n".join(text_lines) + "\n",
    encoding="utf-8"
)

# Export SRT
(output_dir / "final_transcription.srt").write_text(
    "\n".join(srt_lines) + "\n",
    encoding="utf-8"
)

# Export JSON
(output_dir / "final_transcription.json").write_text(
    json.dumps(segments, indent=2, ensure_ascii=False),
    encoding="utf-8"
)

print("Transcription export successful!")
print(f"Total exported segments: {len(segments)}")
print("TXT: outputs/final_transcription.txt")
print("SRT: outputs/final_transcription.srt")
print("JSON: outputs/final_transcription.json")
