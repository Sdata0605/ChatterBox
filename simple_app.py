#!/usr/bin/env python3
import sys
import os
sys.path.insert(0, '/root/chatterbox')

import gradio as gr
import torch
import numpy as np
from chatterbox.mtl_tts import ChatterboxMultilingualTTS, SUPPORTED_LANGUAGES
import torchaudio

# Configuration
DEVICE = "cuda" if torch.cuda.is_available() else "cpu"
print(f"🚀 Simple Chatterbox App running on: {DEVICE}")

# Global model
MODEL = None

def load_model():
    """Load the model"""
    global MODEL
    if MODEL is None:
        print("Loading Chatterbox model...")
        MODEL = ChatterboxMultilingualTTS.from_pretrained(DEVICE)
        print("Model loaded!")
    return MODEL

def generate_speech(text, language, temperature, exaggeration):
    """Generate speech from text"""
    try:
        if not text.strip():
            return None, "Please enter some text"
        
        model = load_model()
        
        print(f"Generating speech for: {text[:50]}...")
        
        # Generate audio
        wav = model.generate(
            text, 
            language_id=language,
            temperature=temperature,
            exaggeration=exaggeration
        )
        
        # Convert to numpy for Gradio
        audio_array = wav.squeeze(0).numpy()
        sample_rate = model.sr
        
        return (sample_rate, audio_array), "✅ Speech generated successfully!"
        
    except Exception as e:
        return None, f"❌ Error: {str(e)}"

# Create simple interface
with gr.Blocks(title="Simple Chatterbox TTS") as demo:
    gr.Markdown("# 🎤 Simple Chatterbox Text-to-Speech")
    gr.Markdown("Enter text below and select language to generate speech.")
    
    with gr.Row():
        with gr.Column():
            text_input = gr.Textbox(
                label="Text to synthesize",
                placeholder="Enter text here...",
                lines=3,
                value="Hello, this is a test of the Chatterbox text-to-speech system."
            )
            
            language_select = gr.Dropdown(
                choices=list(SUPPORTED_LANGUAGES.keys()),
                value="en",
                label="Language"
            )
            
            with gr.Row():
                temperature = gr.Slider(
                    0.1, 2.0, step=0.1, 
                    value=0.8, 
                    label="Temperature"
                )
                exaggeration = gr.Slider(
                    0.1, 2.0, step=0.1, 
                    value=0.5, 
                    label="Exaggeration"
                )
            
            generate_btn = gr.Button("🎤 Generate Speech", variant="primary")
            
        with gr.Column():
            audio_output = gr.Audio(label="Generated Audio")
            status_output = gr.Textbox(label="Status", interactive=False)
    
    # Event handlers
    generate_btn.click(
        fn=generate_speech,
        inputs=[text_input, language_select, temperature, exaggeration],
        outputs=[audio_output, status_output]
    )
    
    # Load model on startup
    demo.load(fn=load_model)

if __name__ == "__main__":
    print("Starting Simple Chatterbox Interface...")
    demo.launch(
        server_port=7864,
        server_name="127.0.0.1",
        share=False
    )