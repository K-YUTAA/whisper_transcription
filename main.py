from voice_input_system import VoiceInputSystem
import sys

if __name__ == "__main__":
    # Configuration
    MODEL_SIZE = "base" # tiny, small, base, medium, large
    ACTIVATION_KEY = "ctrl_l" # Left Control
    LANGUAGE = "ja"
    
    print("Initializing Whisper Voice Input System (MLX)...")
    
    try:
        system = VoiceInputSystem(
            model_size=MODEL_SIZE,
            activation_key=ACTIVATION_KEY,
            language=LANGUAGE
        )
        
        system.start()
    except KeyboardInterrupt:
        print("\nExiting...")
        sys.exit(0)
    except Exception as e:
        print(f"An error occurred: {e}")
        sys.exit(1)
