# Lab Proof – M1.07 Whisper STT Implementation

**Author:** Isata Dionne Koroma
**Programme:** Ironhack AI Consulting & Integration
**Date:** 31 December 2026

## 1. Lab Goal and Artifact Changed

The goal was to implement an AI-powered speech-to-text
workflow using the OpenAI Whisper API.

I implemented guided and unguided transcription,
audio chunking, timestamp alignment and multiple
export formats.

Implementation files:

- [Basic transcription](basic_transcription.py)
- [Guided transcription](guided_transcription.py)
- [Audio chunking](audio_chunking.py)
- [Timestamped transcription](timestamped_transcription.py)
- [Export workflow](export_transcription.py)
- [Healthcare transcription test](tests/healthcare_transcription_test.py)
- [Dependencies](requirements.txt)
- [Environment template](.env.example)
- [Technical documentation](README.md)

## 2. Input, Run and Evidence

### Original transcription experiment

Input: audio/TX048clip.mp3

Audio duration: approximately 104.34 seconds.

Commands:

```bash
python basic_transcription.py
python guided_transcription.py
python audio_chunking.py
python timestamped_transcription.py
python export_transcription.py
```

Observed results:

- Four audio chunks generated.
- Guided and unguided transcriptions compared.
- Nineteen timestamped segments generated.
- TXT, SRT and JSON exports created.

### Synthetic healthcare test

Input: audio/healthcare_test.wav

The recording was generated locally using
Text-to-Speech (TTS).

Reference:

"The patient is scheduled for a total hip replacement.
The surgical team has completed the preoperative
safety checklist."

Command:

```bash
python tests/healthcare_transcription_test.py
```

Observed result:

```text
Exact match: True
```

Evidence:

[Healthcare test result](outputs/healthcare_test_result.json)

No real patient information was used.

## 3. Final Output

The original experiment generated the following
local output files:

- outputs/final_transcription.txt
- outputs/final_transcription.srt
- outputs/final_transcription.json

All three files contained 19 segments.

JSON syntax validation passed.

The synthetic healthcare test achieved a normalized
exact match and a Word Error Rate of 0% for this
individual recording.

The original third-party recording and its derived
transcripts are retained locally because redistribution
permission has not been confirmed.

Reproduction instructions are documented in the
[README](README.md).

## 4. Failure, Limitation and Error Handling

### Technical failure

FFmpeg and FFprobe were initially unavailable
on the Intel-based MacBook.

I resolved this by installing FFmpeg in a separate
Conda environment called whisper-tools and configuring
the terminal PATH.

### Negative testing

Missing audio file:

```text
Error: Test audio file not found.
```

Invalid audio content:

```text
Invalid WAV file: file does not start with RIFF id
```

Both invalid inputs were rejected before API submission.

### Limitation

Context prompting did not eliminate all transcription
errors in the original experiment.

The successful synthetic healthcare test does not
establish general clinical transcription accuracy.

Human verification remains necessary.

## 5. Reusable Rule for the Next Lab

Always verify the working environment, Python version,
dependencies and input data before implementation.

Validate inputs before API requests and validate
outputs before further processing.

Test both successful and unsuccessful scenarios.

Protect API credentials and confidential data.

Document commands, results, limitations and
troubleshooting steps to support reproducibility.
