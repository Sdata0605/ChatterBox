#!/usr/bin/env python3
import sys
import os
sys.path.insert(0, '/root/chatterbox')

import torchaudio as ta
import torch
from chatterbox.tts import ChatterboxTTS

# Automatically detect device
if torch.cuda.is_available():
    device = "cuda"
elif torch.backends.mps.is_available():
    device = "mps"
else:
    device = "cpu"

print(f"Using device: {device}")

try:
    print("Loading Chatterbox TTS model...")
    model = ChatterboxTTS.from_pretrained(device=device)
    print("Model loaded successfully!")
    
    # Test with very short text first
    short_text = "Hello world!"
    print(f"Generating speech for: '{short_text}'")
    wav = model.generate(short_text)
    
    output_file = "/root/chatterbox/test-short.wav"
    ta.save(output_file, wav, model.sr)
    print(f"Audio saved to: {output_file}")
    
    # Check if file was created and get its size
    if os.path.exists(output_file):
        file_size = os.path.getsize(output_file)
        print(f"Audio file size: {file_size} bytes")
        print("✅ Basic TTS functionality test PASSED!")
    else:
        print("❌ Audio file was not created")
        
except Exception as e:
    print(f"❌ Error during TTS generation: {e}")
    import traceback
    traceback.print_exc()