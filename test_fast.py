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
    
    # Test with very short text and fewer sampling steps
    short_text = "Hi!"
    print(f"Generating speech for: '{short_text}'")
    
    # Generate with fewer steps for faster testing
    wav = model.generate(short_text, steps=100)  # Reduced from 1000 to 100
    
    output_file = "/root/chatterbox/test-fast.wav"
    ta.save(output_file, wav, model.sr)
    print(f"Audio saved to: {output_file}")
    
    # Check if file was created and get its size
    if os.path.exists(output_file):
        file_size = os.path.getsize(output_file)
        print(f"Audio file size: {file_size} bytes")
        print("✅ Basic TTS functionality test PASSED!")
        
        # Test multilingual
        print("\n--- Testing Multilingual TTS ---")
        from chatterbox.mtl_tts import ChatterboxMultilingualTTS
        
        print("Loading multilingual model...")
        multilingual_model = ChatterboxMultilingualTTS.from_pretrained(device=device)
        print("Multilingual model loaded successfully!")
        
        french_text = "Bonjour!"
        print(f"Generating French speech for: '{french_text}'")
        wav_fr = multilingual_model.generate(french_text, language_id="fr", steps=100)
        
        output_file_fr = "/root/chatterbox/test-french.wav"
        ta.save(output_file_fr, wav_fr, multilingual_model.sr)
        print(f"French audio saved to: {output_file_fr}")
        
        if os.path.exists(output_file_fr):
            file_size_fr = os.path.getsize(output_file_fr)
            print(f"French audio file size: {file_size_fr} bytes")
            print("✅ Multilingual TTS functionality test PASSED!")
        else:
            print("❌ French audio file was not created")
            
    else:
        print("❌ Audio file was not created")
        
except Exception as e:
    print(f"❌ Error during TTS generation: {e}")
    import traceback
    traceback.print_exc()