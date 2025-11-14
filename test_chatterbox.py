#!/usr/bin/env python3
import sys
import os
sys.path.insert(0, '/root/chatterbox')

import requests
import json

def test_chatterbox_api():
    """Test Chatterbox functionality directly"""
    print("🧪 Testing Chatterbox TTS Generation...")
    
    try:
        # Test multilingual model import and loading
        from chatterbox.mtl_tts import ChatterboxMultilingualTTS
        import torch
        
        device = "cpu"
        print(f"📱 Using device: {device}")
        
        print("🔄 Loading multilingual model...")
        model = ChatterboxMultilingualTTS.from_pretrained(device=device)
        print("✅ Model loaded successfully!")
        
        # Test simple generation
        test_text = "Hello world!"
        print(f"🎤 Generating speech for: '{test_text}'")
        
        wav = model.generate(test_text, language_id="en")
        print(f"✅ Audio generated successfully! Shape: {wav.shape}")
        
        # Save test audio
        import torchaudio
        output_file = "/root/chatterbox/test_generation.wav"
        torchaudio.save(output_file, wav, model.sr)
        
        if os.path.exists(output_file):
            size = os.path.getsize(output_file)
            print(f"✅ Audio saved: {output_file} ({size} bytes)")
            return True
        else:
            print("❌ Failed to save audio file")
            return False
            
    except Exception as e:
        print(f"❌ Error during testing: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_web_interface():
    """Test web interface accessibility"""
    print("\n🌐 Testing Web Interface...")
    
    try:
        # Test main page
        response = requests.get('http://69.62.72.117:7862/', timeout=10)
        if response.status_code == 200:
            print("✅ Web interface accessible")
            return True
        else:
            print(f"⚠️  Web interface returned HTTP {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Web interface error: {e}")
        return False

if __name__ == "__main__":
    print("🔍 Chatterbox Diagnostic Test")
    print("=" * 40)
    
    # Test web interface first
    web_ok = test_web_interface()
    
    # Test TTS generation
    tts_ok = test_chatterbox_api()
    
    print("\n📊 Test Results:")
    print(f"Web Interface: {'✅ PASS' if web_ok else '❌ FAIL'}")
    print(f"TTS Generation: {'✅ PASS' if tts_ok else '❌ FAIL'}")
    
    if web_ok and tts_ok:
        print("\n🎉 Chatterbox is working correctly!")
        print("🌍 Access at: http://69.62.72.117:7862/")
    else:
        print("\n⚠️  Some issues detected. Check logs above.")
        
    print("\n🔧 If you're still seeing 'error' in the browser:")
    print("1. Try refreshing the page")
    print("2. Check browser console for JavaScript errors")
    print("3. Try a simple text input first")
    print("4. Make sure popup blockers are disabled")