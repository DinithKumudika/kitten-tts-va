import ollama
import time
import sounddevice as sd
import numpy as np
from src.asr import get_audio_input
from src.tts import generate_speech
from config import config

LLM_MODEL = config.llm_engine.model_id

def chat_with_llm(user_text, history=None):
     """Sends user text to Ollama and returns the response."""
     if history is None:
          history = []
          
     print(f"User: {user_text}")

     # Token approximation
     words = len(user_text.split())
     approx_tokens = int(words * 1.3) 
     print(f"Word Count: {words} | Approx Tokens: {approx_tokens}")

     start_time = time.time()
     
     system_prompt = (
          f"Your name is {config.generation_defaults.voice}. You are a conversational AI virtual assistant. "
          "You must generate responses that are optimized for Text-to-Speech (TTS). "
          "Keep answers extremely concise and conversational. Do not use markdown formats like bolding, asterisks, bullet points, or code blocks. "
          "Spell out numbers, acronyms, and symbols so they read naturally when spoken aloud."
     )
     
     messages = [{'role': 'system', 'content': system_prompt}]
     formatted_history = format_history(history)
     messages.extend(formatted_history)

     print(f"Formattedf History: {formatted_history}")

     messages.append({'role': 'user', 'content': user_text})
     
     response = ollama.chat(model=LLM_MODEL, messages=messages)
     end_time = time.time()

     response_time = end_time - start_time
     
     print(f"{LLM_MODEL} Response Time: {response_time:.2f} seconds")

     bot_response = response['message']['content']
     print(f"Assistant: {bot_response}")
     return bot_response, response_time

def format_history(history):
     formatted_history = []
     for message in history:
          formatted_history.append({'role': message['role'], 'content': message['content'][0]['text']})
     return formatted_history

def run_assistant():
     print(f"\n[Assistant Active using {LLM_MODEL}]")
     print("\n[Assistant is Ready. Speak into the microphone...] (Ctrl+C to Quit)")

     try:
          while True:
               user_text = get_audio_input()
               
               if user_text.strip():
                    print(f"You: {user_text}")
                    ai_response, _ = chat_with_llm(user_text)
                    print(f"AI: {ai_response}")
                    
                    generate_speech(ai_response)
                    
     except KeyboardInterrupt:
          print("\nShutting down assistant...")
