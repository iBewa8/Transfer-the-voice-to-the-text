# Voice-to-Text and Spoken Response Assistant using Cohere and Vosk

This project allows users to speak through a microphone, convert their speech to text using Vosk, send the transcribed text to Cohere's language model, and then hear the generated reply spoken aloud using pyttsx3.

## Project Overview

- Capture voice input from the microphone
- Transcribe the audio to text using the Vosk speech recognition library
- Generate a smart reply using Cohere's `command-r-plus` model
- Use pyttsx3 to convert the response text into speech

## Requirements

- Python 3.7 or higher
- Required Python libraries:

```bash
pip install sounddevice vosk cohere pyttsx3 python-dotenv
```
## Files
• speech_to_text.py – Main script

• README.md – Project documentation

# Note: The Vosk model is not included in this repository. You must download it manually as described below.

## How to Use
 1. Download the Vosk model manually
You must download the model from the official website:
https://alphacephei.com/vosk/models
Recommended model: vosk-model-small-en-us-0.15
After downloading, extract the folder and place it in the same directory as the Python script.
 2. Create a .env file
Add your Cohere API key like this:

COHERE_API_KEY=your_api_key_here

 3. Run the project

python speech_to_text.py

 4. When prompted, speak clearly into the microphone. The system will transcribe your voice, generate a response using AI, and read the response aloud.

# Notes
 • Vosk is an offline speech recognition engine. It performs well for English but may produce errors depending on background noise, pronunciation, or unclear speech.
 
 • The Vosk model is required and must be downloaded manually before running the project.
 
 • pyttsx3 uses system-installed voices. The quality and language of speech output depends on your operating system.
