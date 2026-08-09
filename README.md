# JARVIS – Intelligent Voice Assistant with Persistent Memory

JARVIS is a Python-based personal voice assistant designed to interact with users through voice commands. It can perform web-based searches, retrieve information, execute utility functions, and maintain persistent memory across sessions.

## Features

- 🎙️ Voice-based user interaction
- 🧠 Persistent memory using JSON
- 🌐 Web browsing and search automation
- 📚 Wikipedia-based information retrieval
- 🧮 Mathematical calculations using SymPy
- 💻 Operating-system level command execution
- ⏰ Date and time utilities
- 🔊 Text-to-speech responses
- 🎲 Dynamic responses and command handling
- 🛠️ Modular Python-based implementation

## Tech Stack

### Programming Language
- Python

### Libraries & Technologies
- SpeechRecognition
- PyWhatKit
- Wikipedia
- SymPy
- JSON
- Python Standard Library
  - `os`
  - `webbrowser`
  - `datetime`
  - `random`
  - `time`

### Development Tools
- Visual Studio Code
- Python Virtual Environment (`venv`)
- macOS Terminal / Zsh

## Project Structure

```text
jarvis_ai/
│
├── jarvis.py
├── jarvis_wake.py
├── memory.json
├── .gitignore
│
└── jarvis_ai/
    └── venv/