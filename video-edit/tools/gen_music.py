import sys
import numpy as np
import soundfile as sf
import torch
from transformers import AutoProcessor, MusicgenForConditionalGeneration

out_dir = sys.argv[1]
prompts = {
    "calm_lofi": "calm chill lofi beat, soft mellow electric piano chords, warm pads, gentle soft drums, relaxing, peaceful, 78 bpm",
    "calm_ambient": "calm peaceful ambient music, soft piano melody, warm airy pads, gentle and relaxing, underwater feeling, no drums, 72 bpm",
}
torch.manual_seed(7)
proc = AutoProcessor.from_pretrained("facebook/musicgen-small")
model = MusicgenForConditionalGeneration.from_pretrained("facebook/musicgen-small")
sr = model.config.audio_encoder.sampling_rate
for name, p in prompts.items():
    inputs = proc(text=[p], padding=True, return_tensors="pt")
    with torch.no_grad():
        audio = model.generate(**inputs, do_sample=True, guidance_scale=3.0, max_new_tokens=1500)
    a = audio[0, 0].cpu().numpy().astype(np.float32)
    a = a / (np.abs(a).max() + 1e-9) * 0.89
    sf.write(f"{out_dir}/{name}.wav", a, sr)
    print(name, len(a) / sr, "s", flush=True)
