# Whisper Voice Input System (MLX)

A high-performance, local voice input tool for macOS (Apple Silicon), powered by `mlx-whisper`.

## Features

- **Local Processing**: Uses Apple's MLX framework to run Whisper models directly on the GPU/Neural Engine. No data leaves your device.
- **Hold-to-Record**: Simply hold the **Left Control** key to record, and release to transcribe.
- **Auto-Paste**: Automatically types the transcribed text into the active application (TextEdit, Browser, IDE, etc.).
- **Smart Filtering**: Ignores short accidental key presses (< 1 second).

## Requirements

- **Hardware**: Mac with Apple Silicon (M1/M2/M3/M4).
- **OS**: macOS 13.0 or later recommended.
- **Python**: Python 3.10 - 3.13 (Python 3.14 is currently not supported by some dependencies).
- **Permissions**:
    - **Microphone**: To record audio.
    - **Accessibility**: To simulate key presses for pasting.

## Installation

1.  **Clone the repository**:
    ```bash
    git clone https://github.com/K-YUTAA/whisper_transcription.git
    cd whisper_transcription
    ```

2.  **Install System Dependencies**:
    ```bash
    brew install portaudio
    ```

3.  **Install Ollama (for Text Formatting)**:
    - Download from [ollama.com](https://ollama.com) or run `brew install ollama`.
    - Start the server: `ollama serve`
    - Pull the model: `ollama pull gemma2:9b-instruct-q4_K_M`

4.  **Set up Python Environment**:
    ```bash
    # Create a virtual environment (use Python 3.13 or lower)
    python3.13 -m venv .venv
    source .venv/bin/activate

    # Install Python packages
    pip install -r requirements.txt
    ```

## Usage

1.  **Start the application**:
    ```bash
    source .venv/bin/activate
    python main.py
    ```

2.  **Grant Permissions**:
    - On first run, macOS will ask for Microphone access. Click **Allow**.
    - The terminal output will likely show a warning about "Input event monitoring". Go to **System Settings > Privacy & Security > Accessibility** and enable your terminal app (e.g., iTerm, VS Code). Restart the terminal if needed.

3.  **Dictate**:
    - Place your cursor in any text field.
    - **Hold down** the **Left Control** (`Ctrl`) key.
    - Speak your text.
    - **Release** the key.
    - The text will be typed automatically.

## Troubleshooting

- **"This process is not trusted!"**: You need to grant Accessibility permissions to your terminal app.
- **No Audio / Hallucinations**: Ensure your microphone is set to 48kHz in Audio MIDI Setup if you experience issues, though the code now handles resampling automatically.
- **Paste fails**: Try pressing `Cmd+V` manually. If auto-paste fails, the text is still copied to your clipboard.

## License

MIT
