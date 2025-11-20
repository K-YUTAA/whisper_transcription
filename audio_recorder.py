import pyaudio
import webrtcvad
import numpy as np
from collections import deque
import time

class AudioRecorder:
    def __init__(self, audio_queue):
        self.RATE = 48000 # Match hardware native rate
        self.CHUNK = 1440  # 30ms @ 48kHz
        self.FORMAT = pyaudio.paInt16
        self.CHANNELS = 1
        # self.vad = webrtcvad.Vad(2) # Not needed for hold-to-record
        self.audio_queue = audio_queue
        self.buffer = [] # Use list instead of deque for unlimited buffer
        self.is_recording = False
        self.stream = None
        self.audio = None

    def start(self):
        self.buffer = [] # Clear buffer on start
        self.audio = pyaudio.PyAudio()
        self.stream = self.audio.open(
            format=self.FORMAT,
            channels=self.CHANNELS,
            rate=self.RATE,
            input=True,
            frames_per_buffer=self.CHUNK,
            stream_callback=self.callback
        )
        self.is_recording = True
        print("Recording started...")
        
    def callback(self, in_data, frame_count, time_info, status):
        if not self.is_recording:
            return (None, pyaudio.paComplete)

        # For Hold-to-Record, we capture EVERYTHING.
        # No VAD needed.
        self.buffer.append(np.frombuffer(in_data, dtype=np.int16))
        
        return (in_data, pyaudio.paContinue)
    
    def stop(self):
        self.is_recording = False
        if self.stream:
            self.stream.stop_stream()
            self.stream.close()
        if self.audio:
            self.audio.terminate()
        
        # Return all data collected
        if len(self.buffer) > 0:
            full_audio = np.concatenate(self.buffer)
            self.buffer.clear()
            return full_audio
        return np.array([], dtype=np.int16)
