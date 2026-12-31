# Whisper STT Implementation

This repository contains everything you need for this lab.

## Files

- [`instructions.md`](./instructions.md) — the lab instructions
- [`rubric.md`](./rubric.md) — how your submission is graded; this is what the AI reviewer checks your PR against

## How to complete this lab

1. **Fork** this repository.
2. Do the work described in `instructions.md`, committing to your fork.
3. Open a **pull request** back into this repository.
4. You'll receive **AI feedback** on your PR based on `rubric.md`. Address any blocking feedback and push updates to the same PR.

## Submission hygiene

- Keep this repository scoped to this lab only — no unrelated projects or personal files.
- Use clear, descriptive filenames.
- Remove secrets, API keys, and tokens before committing.

---

## Project Implementation

### Lab M1.07 – Whisper STT Implementation

**Author:** Isata Dionne Koroma
**Programme:** Ironhack AI Consulting & Integration
**Date:** 31 December 2026

### 1. Project Overview

This project implements an AI-powered speech-to-text
workflow using the OpenAI Whisper API.

The implementation includes:

- Audio preprocessing and format conversion.
- Guided and unguided transcription.
- Audio chunking for longer recordings.
- Timestamp extraction and global timestamp alignment.
- Transcription export in TXT, SRT and JSON formats.
- Input validation and error handling.
- Synthetic healthcare transcription testing.

### 2. Technical Environment

- Operating system: macOS
- Architecture: Intel x86_64
- Development environment: Visual Studio Code
- Python: 3.11.13
- Conda environment: ai-consulting
- FFmpeg and FFprobe: 9.1
- AI model: whisper-1
- Version control: Git and GitHub

### 3. Dependencies and Environment Setup

Create and activate a compatible Python environment:

```bash
conda create -n ai-consulting python=3.11.13
conda activate ai-consulting
pip install -r requirements.txt
python -m pip check
```

The commands above are for a fresh installation.

FFmpeg was installed in a separate Conda environment
to avoid modifying existing Python dependencies:

```bash
conda create -n whisper-tools -c conda-forge ffmpeg=9.1.0
export PATH="$(conda info --base)/envs/whisper-tools/bin:$PATH"
```

Verify the environment:

```bash
python --version
ffmpeg -version
ffprobe -version
python -m pip check
```

### 4. API Authentication and Security

Copy the environment template:

```bash
cp .env.example .env
chmod 600 .env
```

Add a valid OpenAI API key to the local .env file.

The API key must never be hardcoded, committed
to Git or published on GitHub.

The .gitignore file excludes sensitive credentials,
local audio files, generated chunks and Python caches.

### 5. Implementation Files

| File                                   | Purpose                                 |
| -------------------------------------- | --------------------------------------- |
| basic_transcription.py                 | Unguided transcription                  |
| guided_transcription.py                | Context-guided transcription            |
| audio_chunking.py                      | Audio segmentation                      |
| timestamped_transcription.py           | Timestamp extraction and alignment      |
| export_transcription.py                | TXT, SRT and JSON export                |
| tests/healthcare_transcription_test.py | Healthcare transcription and validation |
| requirements.txt                       | Python dependencies                     |
| .env.example                           | API configuration template              |

### 6. Input Data and Provenance

The initial experiment used a historical interview
recording from the Dictionary of American Regional
English (DARE), University of Wisconsin.

Source:
https://dare.wisc.edu/audio/texas-export-shipping-to-mexico/

Original filename: TX048clip.mp3

Audio duration: approximately 104.34 seconds.

The recording was divided into four chunks.

Third-party audio and derived transcripts should not
be redistributed without appropriate permission.

A separate synthetic healthcare recording was generated
locally using the macOS text-to-speech utility.

No real patient information was used.

### 7. Execution Workflow

Create the required local directories:

```bash
mkdir -p audio chunks outputs tests
```

Obtain an authorised audio recording and prepare the
input files expected by the scripts before execution.

Execute the workflow in the following order:

```bash
python basic_transcription.py
python guided_transcription.py
python audio_chunking.py
python timestamped_transcription.py
python export_transcription.py
```

Transcription requests require internet access,
a valid API key and available API credits.

### 8. Implementation Results

- Original audio duration: 104.34 seconds.
- Number of audio chunks: 4.
- Number of timestamped segments: 19.
- Export formats: TXT, SRT and JSON.
- JSON syntax validation: passed.
- Cross-format segment count: 19 in each format.

Guided and unguided transcription results were compared.

Context prompting influenced formatting and terminology,
but did not eliminate all recognition errors.

### 9. Synthetic Healthcare Test

Reference text:

"The patient is scheduled for a total hip replacement.
The surgical team has completed the preoperative
safety checklist."

Generate the synthetic recording on macOS:

```bash
say -v Samantha -o audio/healthcare_test.aiff "The patient is scheduled for a total hip replacement. The surgical team has completed the preoperative safety checklist."
```

Convert the recording:

```bash
ffmpeg -i audio/healthcare_test.aiff -ar 16000 -ac 1 audio/healthcare_test.wav
```

Execute the test:

```bash
python tests/healthcare_transcription_test.py
```

Test results:

- Audio duration: approximately 6.86 seconds.
- Sample rate: 16,000 Hz.
- Channels: mono.
- Normalized exact match: True.
- Word Error Rate: 0% for this synthetic sample.

Evidence:
[Healthcare test result](outputs/healthcare_test_result.json)

### 10. Reliability Testing

| Test                          | Result |
| ----------------------------- | ------ |
| Python syntax validation      | Passed |
| Valid audio transcription     | Passed |
| Ground truth comparison       | Passed |
| JSON validation               | Passed |
| Cross-format segment count    | Passed |
| Missing audio file detection  | Passed |
| Invalid WAV content detection | Passed |

Invalid inputs were rejected before API submission.

### 11. Troubleshooting

#### Missing FFmpeg and FFprobe

Problem:
Required multimedia processing tools were unavailable.

Solution:
Installed FFmpeg in an isolated Conda environment
and configured the terminal PATH.

#### Dependency compatibility

Problem:
The Intel-based MacBook required careful management
of Python and multimedia dependencies.

Solution:
Reused the compatible Python 3.11.13 environment
and avoided unnecessary dependency upgrades.

#### Invalid audio input

Problem:
Missing files and files with misleading extensions
could cause transcription failures.

Solution:
Implemented file existence, size and WAV structure
validation before API requests in the healthcare test.

### 12. Limitations

- Cloud transcription requires internet access.
- API usage may incur costs.
- Speech recognition can misinterpret terminology.
- Prompting does not guarantee transcription accuracy.
- Chunk boundaries may affect contextual continuity.
- Speaker identification was not implemented.
- Synthetic test results cannot establish clinical accuracy.
- Human verification remains essential.

### 13. Healthcare and Research Applications

Potential applications include:

- Medical dictation.
- Clinical documentation support.
- Qualitative research interview transcription.
- Expert interview transcription.
- Healthcare quality management.
- Surgical education and subtitle generation.

Real healthcare and research applications require
appropriate consent, confidentiality, data protection,
human verification and regulatory assessment.

### 14. Audio Input Preparation and Reproducibility

The original audio recording must be obtained
from the documented source with appropriate permission.

Save the authorised recording as:

`audio/TX048clip.mp3`

Create the 30-second sample required for guided
and unguided transcription:

```bash
ffmpeg -i audio/TX048clip.mp3 -t 30 audio/sample_short.wav
```

Verify the input files:

```bash
ls -lh audio/TX048clip.mp3 audio/sample_short.wav
```

Inspect the audio properties:

```bash
ffprobe -v error -show_format -show_streams audio/sample_short.wav
```

The full MP3 recording is used for audio chunking,
while the shorter WAV recording is used for
guided and unguided transcription.

Local audio files and generated chunks are excluded
from version control.

The synthetic healthcare test can be reproduced
independently using the commands in Section 9.

Only authorised recordings should be submitted
to external transcription services.

### 15. Learning Reflection

#### 1. Speech-to-Text: How does Whisper convert audio to text?

Whisper is an automatic speech recognition (ASR)
model based on a Transformer encoder-decoder
architecture.

It converts audio signals into a log-Mel spectrogram,
which represents audio frequencies over time.

The encoder processes the audio representation,
while the decoder generates the corresponding text.

In this lab, I accessed the Whisper-1 model through
the OpenAI API using Python and an API key.

I also learned the difference between cloud-based
Whisper and locally deployed Whisper models.

#### 2. Prompts: How do prompts improve transcription accuracy?

Prompts provide contextual information that can help
Whisper recognise specialised terminology, technical
expressions and domain-specific vocabulary.

I compared guided and unguided transcription using
the same 30-second audio recording.

The guided approach included terminology related
to international trade, customs and export shipping.

The results demonstrated differences in formatting
and terminology. However, prompting did not eliminate
all recognition errors.

Therefore, prompts can support transcription accuracy
but do not replace human verification.

#### 3. Chunking: Why is chunking necessary for long audio files?

Chunking divides lengthy audio recordings into
smaller, manageable segments.

It helps manage API file size restrictions, memory
requirements, processing time and failure recovery.

In this lab, I divided a recording of approximately
104.34 seconds into four audio chunks.

The first three chunks were 30 seconds long,
while the final chunk was approximately 14.34 seconds.

Chunking also allows individual segments to be
reprocessed without repeating the entire recording.

However, chunk boundaries may interrupt speech
and reduce contextual continuity.

#### 4. Timestamps: How are timestamps useful in transcriptions?

Timestamps indicate when individual speech segments
begin and end within an audio recording.

They support navigation, traceability, subtitle
generation and verification against the original audio.

In this lab, I converted chunk-relative timestamps
into global timestamps and generated 19 segments.

I exported the results into TXT, SRT and JSON formats.

A cross-format consistency check confirmed that
all three files contained 19 segments.

Timestamps are particularly valuable in qualitative
research because researchers can locate relevant
interview statements and verify their context.

#### 5. API Usage: What are best practices for using the Whisper API?

Best practices include:

- Store API keys securely in environment variables.
- Never hardcode or publish API credentials.
- Validate audio files before submitting requests.
- Check file formats and file size restrictions.
- Configure appropriate timeouts and bounded retries.
- Handle API failures and invalid responses.
- Monitor API usage and associated costs.
- Validate and document generated outputs.
- Use only authorised audio recordings.
- Protect confidential and personal information.
- Apply human verification where accuracy is critical.

I used a local .env file, an .env.example template
and .gitignore to protect sensitive credentials.

#### 6. Error Handling: What challenges did you face with audio processing?

One major challenge was the absence of FFmpeg
and FFprobe on the Intel-based MacBook.

I resolved this by installing FFmpeg in a separate
Conda environment called whisper-tools and configuring
the terminal PATH.

This approach avoided unnecessary modifications
to the existing Python environment.

I also implemented input validation and performed
negative testing.

The application correctly detected:

- A nonexistent audio file.
- A file with a WAV extension but invalid audio content.

Both invalid inputs were rejected before an API
request was made.

I learned that checking a filename extension alone
is insufficient. The actual file structure must
also be validated.

### 16. Personal Learning Outcomes

This lab helped me understand the relationship between
speech recognition, audio preprocessing, API integration,
data validation and structured output generation.

I also explored a healthcare-specific use case by
generating a synthetic medical audio recording using
Text-to-Speech (TTS) and transcribing it using
Speech-to-Text (STT).

The transcription achieved a normalized exact match
with the reference text and a Word Error Rate of 0%
for this individual synthetic recording.

This result does not establish general clinical
transcription accuracy.

With my background in healthcare and health sciences,
I recognise the potential of speech recognition for
qualitative research, expert interviews, clinical
documentation and surgical education.

A potential future project would be an AI-Assisted
Qualitative Research Assistant combining automated
transcription, timestamps, pseudonymisation,
human verification and qualitative data analysis support.

This would require appropriate research ethics,
data protection and scientific validation.
