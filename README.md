# 🐾 KittenTTS Voice Assistant

A complete, end-to-end voice assistant web interface built with Gradio. The assistant uses Moonshine ASR for speech-to-text, Ollama (Gemma 3) for the LLM conversations, and KittenTTS for text-to-speech.

![UI Output Example](./examples/example-ui.png) <!-- Update this path if an actual demo image exists -->

## Features
- **Speech-to-Text**: Fast ASR using Moonshine
- **LLM Contextual Chat**: Context-aware conversation powered by Ollama and Gemma 3
- **Text-to-Speech**: High quality, local TTS via KittenTTS
- **Performance Benchmarking**: The Gradio UI displays latency metrics for each step (ASR, LLM, TTS, Total)

## Setup Instructions

### 1. Prerequisites
You need python >= 3.10 and `uv` to manage the project dependencies.

### 2. Install Project Dependencies
Use `uv` to install the requirements and sync up the virtual environment:
```bash
uv pip install -r requirements.txt
# or just run:
uv sync
```

### 3. Setup Ollama & Language Model
1. **Install Ollama:** Follow the instructions on the [Ollama Download Page](https://ollama.com/download) to install the app for your OS.
2. **Download Model:** Open a terminal and download the Gemma 3 (4b) model (or whichever model you specified in `config.yaml`):
```bash
ollama run gemma3:4b
```

### 4. Setup Moonshine ASR Models
Moonshine models will automatically download the first time you transcribe audio, but you can also preload them:
```bash
uv run python -m moonshine_voice.download
```

### 5. Setup KittenTTS Models
The KittenTTS models load directly via the HuggingFace Hub using the repository ID specified in `config.yaml` (`KittenML/kitten-tts-mini-0.8`) or follow the instructions on the [KittenTTS GitHub Page](https://github.com/KittenML/KittenTTS) to install it for your OS.

## Usage
Start the Gradio interface:
```bash
uv run python app.py
```
This will start a local server, usually accessible at `http://127.0.0.1:7860`. Open this cleanly in your browser and click "Speak to Assistant" or type in the textbox to begin!
