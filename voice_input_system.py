import queue
import threading
import tempfile
import os
import numpy as np
import scipy.io.wavfile as wav
import scipy.signal
import mlx_whisper
from audio_recorder import AudioRecorder
from hotkey_listener import HotkeyListener
from auto_paste import AutoPaste
from text_formatter import TextFormatter

class VoiceInputSystem:
    def __init__(self, model_size, activation_key, language):
        self.model_size = model_size
        self.audio_queue = queue.Queue()
        self.recorder = AudioRecorder(self.audio_queue)
        # Pass start and stop methods directly
        self.hotkey = HotkeyListener(activation_key, self.start_recording, self.stop_recording)
        self.paster = AutoPaste()
        self.formatter = TextFormatter() # Initialize formatter
        self.is_recording = False
        self.language = language
        
    # def toggle_recording(self): # Removed
    #     if not self.is_recording:
    #         self.start_recording()
    #     else:
    #         self.stop_recording()
    
    def start_recording(self):
        if self.is_recording:
            return
        print("Recording started (Hold Ctrl)...")
        self.is_recording = True
        self.recorder.start()
        
    def stop_recording(self):
        if not self.is_recording:
            return
            
        self.is_recording = False
        print("Stopping recording...")
        audio_data = self.recorder.stop()
        
        if len(audio_data) == 0:
            print("No audio recorded.")
            return

        # Ignore short recordings (< 1.0s) to prevent accidental triggers (e.g. Ctrl+C)
        # Sample rate is 48000 Hz
        if len(audio_data) < 48000:
            print("Recording too short (< 1s). Ignoring.")
            return

        # Process in a separate thread to not block the hotkey listener?
        # For simplicity, we'll do it here, but it might freeze the UI/Hotkey for a moment.
        # Given it's a CLI tool, it's fine.
        self.transcribe_and_paste(audio_data)
    
    def transcribe_and_paste(self, audio_data):
        # Resample from 48kHz to 16kHz for Whisper
        original_rate = 48000
        target_rate = 16000
        samples = len(audio_data)
        new_samples = int(samples * target_rate / original_rate)
        
        # scipy.signal.resample expects float array, but we have int16. 
        # It returns float. We should cast back to int16 or keep as float for wav write?
        # wav.write handles float32 [-1, 1] or int16.
        # Let's convert to float32 for resampling and keep it.
        
        audio_float = audio_data.astype(np.float32) / 32768.0
        resampled_audio = scipy.signal.resample(audio_float, new_samples)
        
        # Check audio levels (on resampled float data)
        max_amp = np.max(np.abs(resampled_audio))
        print(f"Audio duration: {len(resampled_audio)/16000:.2f}s, Max Amplitude: {max_amp:.4f}")
        
        if max_amp < 0.01: # Threshold for absolute silence/noise (approx 327 in int16)
            print("Warning: Audio seems silent. Check microphone settings.")
            return

        print("Transcribing...")
        
        # Save to debug file
        debug_filename = "last_recording.wav"
        # Write as float32
        wav.write(debug_filename, 16000, resampled_audio)
        print(f"Saved debug audio to {debug_filename}")
            
        try:
            # Transcribe using MLX Whisper
            result = mlx_whisper.transcribe(
                debug_filename, 
                path_or_hf_repo=f"mlx-community/whisper-{self.model_size}-mlx",
                language=self.language
            )
            
            text = result['text'].strip()
            print(f"Transcribed: {text}")
            
            if text:
                # Format text using Ollama
                formatted_text = self.formatter.format_text(text)
                self.paster.paste(formatted_text)
                
        except Exception as e:
            print(f"Error during transcription: {e}")
    
    def start(self):
        print(f"System started. Press {self.hotkey.activation_key} to toggle recording.")
        self.hotkey.start()
