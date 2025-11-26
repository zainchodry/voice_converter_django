# Voice Converter Django

## Project Overview
**Voice Converter Django** is a web application built with **Django** that allows users to:

1. Convert **text to voice** using multiple TTS (Text-to-Speech) models.
2. Convert **voice to voice** by recording live audio or uploading files, transcribing using **Whisper**, and generating new voice output.
3. Choose from multiple voice types, including male, female, robotic, and narrator voices.
4. Experience a smooth and professional interface, similar to modern apps like WhatsApp or Telegram for live voice interactions.

This project leverages:
- **Coqui TTS** for high-quality text-to-speech.
- **Whisper** for speech-to-text transcription.
- **gTTS** as a fallback.
- **Pydub** for audio format conversion.
- Modern HTML/CSS and JS for live voice recording functionality.

---

## Features

### Text to Voice
- Users can input text and select a voice type.
- Generates audio in **WAV** and **MP3** format.
- Supports multiple voice models (male/female/robotic/narrator).

### Voice to Voice
- Users can upload an audio file or record live audio.
- Uses **Whisper** to transcribe the audio to text.
- Converts the text into selected voice using TTS.
- Downloadable **converted audio** in MP3 format.
- Live voice recording feature for instant voice conversion.

### Voice Models
| Voice Type | Model |
|------------|-------|
| Female 1   | tts_models/en/ljspeech/tacotron2-DDC |
| Female 2   | tts_models/en/ljspeech/glow-tts |
| Male 1     | tts_models/en/vctk/vits |
| Male 2     | tts_models/en/vctk/tacotron2-DDC |
| Robotic    | tts_models/en/ek1/tacotron2 |
| Narrator   | tts_models/en/multi-dataset/tortoise-v2 |

---

## Installation

### 1. Clone the repository
```bash
git clone https://github.com/zainchodry/voice_converter_django.git
cd voice_converter_django
