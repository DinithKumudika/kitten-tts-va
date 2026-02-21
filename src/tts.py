from kittentts import KittenTTS
import soundfile as sf
import os
import time
import uuid
import sounddevice as sd
import sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import config

TTS_MODEL = config.model.repo_id
SAMPLE_RATE = config.audio_output.sample_rate

print(f"--- Loading TTS model: {TTS_MODEL}... ---")
m = KittenTTS(TTS_MODEL)

def generate_speech(text, play_local=False):
     # available_voices : ['Bella', 'Jasper', 'Luna', 'Bruno', 'Rosie', 'Hugo', 'Kiki', 'Leo']
     os.makedirs(config.paths.output, exist_ok=True)
     
     unique_id = f"{int(time.time())}_{uuid.uuid4().hex[:8]}"
     file_path = f'./{config.paths.output}/output_{unique_id}.{config.audio_output.format}'

     generate_start = time.time()
     audio_data = m.generate(text, voice=config.generation_defaults.voice, speed=config.generation_defaults.speed)
     generate_end = time.time()

     print(f"TTS Speech Generation Time: {generate_end - generate_start:.2f} seconds")

     sf.write(file_path, audio_data, SAMPLE_RATE)
     print(f"Speech generated successfully: {file_path}")
     
     if play_local:
          sd.play(audio_data, SAMPLE_RATE)
          sd.wait()
          print(f"Assistant said: {text}")
     
     return file_path, generate_end - generate_start

