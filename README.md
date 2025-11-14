# Chatterbox TTS

A simple, minimal guide explaining only what you need to install and use the tool.

---

# Installation

### **Install via pip (recommended)**

```bash
pip install chatterbox-tts
```

### **Install from source**

```bash
git clone https://github.com/resemble-ai/chatterbox.git
cd chatterbox
pip install -e .
```

Python **3.11** works best.

---

# Usage

### **English TTS Example**

```python
import torchaudio as ta
from chatterbox.tts import ChatterboxTTS

model = ChatterboxTTS.from_pretrained(device="cuda")

text = "Hello! This is a test."
wav = model.generate(text)

ta.save("output.wav", wav, model.sr)
```

### **Multilingual Example**

```python
import torchaudio as ta
from chatterbox.mtl_tts import ChatterboxMultilingualTTS

model = ChatterboxMultilingualTTS.from_pretrained(device="cuda")

text = "Bonjour, comment ça va?"
wav = model.generate(text, language_id="fr")

ta.save("output-fr.wav", wav, model.sr)
```

---

# Optional: Custom Voice

```python
wav = model.generate(
    "Your text here.",
    audio_prompt_path="your_voice.wav"
)
```

---

# Examples

Check:

* `example_tts.py`
* `example_vc.py`

---

# Citation

```
@misc{chatterboxtts2025,
  title        = {Chatterbox-TTS},
  year         = {2025},
  howpublished = {GitHub repository}
}
```
