import pyaudio

p = pyaudio.PyAudio()

print("Available Audio Devices:")
for i in range(p.get_device_count()):
    dev = p.get_device_info_by_index(i)
    if dev['maxInputChannels'] > 0:
        print(f"Index {i}: {dev['name']} (Channels: {dev['maxInputChannels']})")

default_input = p.get_default_input_device_info()
print(f"\nDefault Input Device: Index {default_input['index']} - {default_input['name']}")

p.terminate()
