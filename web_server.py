#!/usr/bin/env python3
import gradio as gr
import sys
import os
import tempfile
import torchaudio as ta

# Add chatterbox to path
sys.path.append('/root/chatterbox/src')
from chatterbox.tts import ChatterboxTTS
from chatterbox.mtl_tts import ChatterboxMultilingualTTS

# Initialize models
print("Loading Chatterbox models...")
model = ChatterboxTTS.from_pretrained(device="cpu")
multilingual_model = ChatterboxMultilingualTTS.from_pretrained(device="cpu")
print("Models loaded successfully!")

def generate_tts(text, language="en", use_multilingual=False, audio_prompt=None):
    try:
        if use_multilingual:
            wav = multilingual_model.generate(text, language_id=language, audio_prompt_path=audio_prompt if audio_prompt else None)
        else:
            wav = model.generate(text, audio_prompt_path=audio_prompt if audio_prompt else None)
        
        # Save to temporary file
        with tempfile.NamedTemporaryFile(delete=False, suffix='.wav') as f:
            ta.save(f.name, wav, model.sr)
            return f.name
    except Exception as e:
        return f"Error: {str(e)}"

# Create Gradio interface
with gr.Blocks(title="Chatterbox TTS") as demo:
    gr.Markdown("# Chatterbox TTS Server")
    gr.Markdown("Text-to-Speech generation with Chatterbox")
    
    with gr.Row():
        with gr.Column():
            text_input = gr.Textbox(label="Text to synthesize", lines=3)
            language = gr.Dropdown(
                choices=["en", "fr", "es", "de", "it", "pt", "ru", "zh", "ja", "ko", "ar", "hi"],
                value="en",
                label="Language (for multilingual)"
            )
            use_multilingual = gr.Checkbox(label="Use Multilingual Model", value=False)
            audio_prompt = gr.Audio(label="Reference Audio (optional)", type="filepath")
            generate_btn = gr.Button("Generate Speech")
        
        with gr.Column():
            audio_output = gr.Audio(label="Generated Audio")
    
    generate_btn.click(
        generate_tts,
        inputs=[text_input, language, use_multilingual, audio_prompt],
        outputs=[audio_output]
    )

if __name__ == "__main__":
    demo.launch(server_name="0.0.0.0", server_port=8002, share=False)