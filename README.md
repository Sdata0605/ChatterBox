# Chatterbox TTS

This guide provides simple instructions to set up and run Chatterbox TTS.

## Installation
Install the package using pip:
```shell
pip install chatterbox-tts
```

Alternatively, install from source:
```shell
# Create a new conda environment with Python 3.11
conda create -yn chatterbox python=3.11
conda activate chatterbox

# Clone the repository
git clone https://github.com/resemble-ai/chatterbox.git
cd chatterbox

# Install in editable mode
pip install -e .
```

## Usage
Here's a basic example to generate speech from text:
```python
import torchaudio as ta
from chatterbox.tts import ChatterboxTTS

# Load the model
model = ChatterboxTTS.from_pretrained(device="cuda")

# Text to synthesize
text = "Hello, this is a test of Chatterbox TTS."

# Generate speech
wav = model.generate(text)

# Save the output
ta.save("output.wav", wav, model.sr)
```

You can also use the multilingual model:
```python
from chatterbox.mtl_tts import ChatterboxMultilingualTTS

multilingual_model = ChatterboxMultilingualTTS.from_pretrained(device="cuda")

# Generate speech in a specific language
wav = multilingual_model.generate("Bonjour, comment Ã§a va?", language_id="fr")

# Save the output
ta.save("french_output.wav", wav, multilingual_model.sr)
```

## Notes
- Ensure you have a compatible GPU for faster synthesis.
- For detailed examples, refer to the `example_tts.py` and `example_vc.py` files in the repository.

## Support
For questions and support, join our Discord:
[Join Discord](https://discord.gg/rJq9cRJBJ6)

## License
This project is licensed under the MIT License.

Enjoy using Chatterbox TTS!
