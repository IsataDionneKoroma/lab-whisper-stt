import os
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI, OpenAIError

# Load API key securely
load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    raise SystemExit("Error: OPENAI_API_KEY is missing.")

# Define input and output paths
audio_path = Path("audio/sample_short.wav")
output_dir = Path("outputs")

# Validate input file
if not audio_path.is_file():
    raise SystemExit("Error: Audio file not found.")

if not 0 < audio_path.stat().st_size < 25_000_000:
    raise SystemExit("Error: Invalid audio file size.")

output_dir.mkdir(exist_ok=True)

# Initialize OpenAI client
client = OpenAI(
    api_key=api_key,
    timeout=60.0,
    max_retries=2
)

# Transcribe audio with a context prompt
try:
    with audio_path.open("rb") as audio_file:
        transcript = client.audio.transcriptions.create(
            model="whisper-1",
            file=audio_file,
            response_format="json",
            prompt="International trade, Mexican customs, "
                   "pedimentos, export shipping, commercial "
                   "invoices, appraisal sheets and freight."
        )
except OpenAIError as error:
    raise SystemExit(
        f"Transcription failed: {type(error).__name__}"
    )

# Validate transcription output
text = getattr(transcript, "text", None)

if not isinstance(text, str) or not text.strip():
    raise SystemExit("Error: Empty or invalid transcription.")

# Save raw response
(output_dir / "guided_response.json").write_text(
    transcript.model_dump_json(indent=2),
    encoding="utf-8"
)

# Save transcription text
(output_dir / "guided_transcription.txt").write_text(
    text.strip(),
    encoding="utf-8"
)

print("Transcription successful!")
print(text)
print("Results saved in outputs/")