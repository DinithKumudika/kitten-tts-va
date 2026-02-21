import time
import sounddevice as sd
from moonshine_voice import get_model_for_language
from moonshine_voice.transcriber import Transcriber
from moonshine_voice.utils import load_wav_file

# Configuration
SAMPLE_RATE = 16000     # Expected audio sample rate
DURATION = 5            # Seconds to listen per "chunk"

print(f"--- Loading Moonshine ASR model... ---")
model_path, model_arch = get_model_for_language(wanted_language="en")
model = Transcriber(model_path=model_path, model_arch=model_arch)

def get_audio_input():
     """Records audio and returns the transcribed text string."""

     print("\n[Assistant is listening...]")

     recording = sd.rec(int(DURATION * SAMPLE_RATE), 
          samplerate=SAMPLE_RATE, 
          channels=1, 
          dtype='float32'
     )
     sd.wait()
     audio_data = recording.flatten().tolist()
     transcript = model.transcribe_without_streaming(audio_data, SAMPLE_RATE)

     text = " ".join([line.text.strip() for line in transcript.lines])
     
     return text

def transcribe_file(file_path):
     """Transcribes an audio file provided by Gradio."""
     if file_path is None:
          return "", 0.0
     
     start_time = time.time()
     audio_data, sample_rate = load_wav_file(file_path)
     transcript = model.transcribe_without_streaming(audio_data, sample_rate)
     text = " ".join([line.text.strip() for line in transcript.lines])
     end_time = time.time()
     
     asr_time = end_time - start_time
     print(f"ASR Transcription Time: {asr_time:.2f} seconds")
     
     return text, asr_time