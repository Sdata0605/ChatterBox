#!/usr/bin/env python3
import sys
import os
sys.path.insert(0, '/root/chatterbox')

print("=== Chatterbox Installation Test ===")

# Test imports
try:
    import torch
    print("✅ PyTorch imported successfully")
    print(f"   PyTorch version: {torch.__version__}")
    print(f"   CUDA available: {torch.cuda.is_available()}")
except ImportError as e:
    print(f"❌ PyTorch import failed: {e}")

try:
    import torchaudio
    print("✅ TorchAudio imported successfully")
    print(f"   TorchAudio version: {torchaudio.__version__}")
except ImportError as e:
    print(f"❌ TorchAudio import failed: {e}")

try:
    from chatterbox.tts import ChatterboxTTS
    print("✅ ChatterboxTTS imported successfully")
except ImportError as e:
    print(f"❌ ChatterboxTTS import failed: {e}")

try:
    from chatterbox.mtl_tts import ChatterboxMultilingualTTS
    print("✅ ChatterboxMultilingualTTS imported successfully")
except ImportError as e:
    print(f"❌ ChatterboxMultilingualTTS import failed: {e}")

try:
    import gradio
    print("✅ Gradio imported successfully")
    print(f"   Gradio version: {gradio.__version__}")
except ImportError as e:
    print(f"❌ Gradio import failed: {e}")

# Test device detection
if torch.cuda.is_available():
    device = "cuda"
elif torch.backends.mps.is_available():
    device = "mps"
else:
    device = "cpu"

print(f"\n🖥️  Using device: {device}")

# Test model loading (this will take time)
print("\n=== Testing Model Loading ===")
try:
    print("Loading ChatterboxTTS model...")
    model = ChatterboxTTS.from_pretrained(device=device)
    print("✅ ChatterboxTTS model loaded successfully!")
    
    print("Loading ChatterboxMultilingualTTS model...")
    multilingual_model = ChatterboxMultilingualTTS.from_pretrained(device=device)
    print("✅ ChatterboxMultilingualTTS model loaded successfully!")
    
    print("\n🎉 All tests passed! Chatterbox is ready to use.")
    print("\n📝 Usage Examples:")
    print("1. Web Interface: http://localhost:7861 (Gradio TTS App)")
    print("2. Python API:")
    print("   from chatterbox.tts import ChatterboxTTS")
    print("   model = ChatterboxTTS.from_pretrained()")
    print("   wav = model.generate('Hello world!')")
    
except Exception as e:
    print(f"❌ Model loading failed: {e}")
    import traceback
    traceback.print_exc()

print("\n=== Installation Complete ===")