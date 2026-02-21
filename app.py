import gradio as gr
import src.asr as asr
import src.tts as tts
import src.assistant as assistant
import time
from config import config

def process_interaction(audio_path, text_input, history):
     total_start = time.time()
     user_message = ""
     asr_time = 0.0
     
     if audio_path:
          user_message, asr_time = asr.transcribe_file(audio_path)
     elif text_input:
          user_message = text_input

     if not user_message.strip():
          return history, None, "", "", "", "", ""

     ai_text, llm_time = assistant.chat_with_llm(user_message, history)

     audio_response_path, tts_time = tts.generate_speech(ai_text)

     history.append({"role": "user", "content": user_message})
     history.append({"role": "assistant", "content": ai_text})
     
     asr_time_str = f"{asr_time:.2f}s" if asr_time > 0 else "N/A"
     total_time = time.time() - total_start
     return history, audio_response_path, "", asr_time_str, f"{llm_time:.2f}s", f"{tts_time:.2f}s", f"{total_time:.2f}s"

with gr.Blocks(title=config.ui.title) as demo:
     gr.Markdown(f"# {config.ui.title}\n{config.ui.description}")

     chatbot = gr.Chatbot(label="Conversation History")

     with gr.Row():
          with gr.Column(scale=4):
               audio_input = gr.Audio(sources="microphone", type="filepath", label="Speak to Assistant")
               text_input = gr.Textbox(placeholder="Or type here...", label="Text Input")
               submit_btn = gr.Button("Send", variant="primary")

          with gr.Column(scale=2):
               audio_output = gr.Audio(label="Assistant Voice", autoplay=True)
               with gr.Row():
                    asr_time_out = gr.Textbox(label="ASR Time", interactive=False)
                    llm_time_out = gr.Textbox(label="LLM Time", interactive=False)
                    tts_time_out = gr.Textbox(label="TTS Time", interactive=False)
                    total_time_out = gr.Textbox(label="Total Time", interactive=False)
               clear_btn = gr.Button("Clear Chat")

     submit_btn.click(
          process_interaction, 
          inputs=[audio_input, text_input, chatbot], 
          outputs=[chatbot, audio_output, text_input, asr_time_out, llm_time_out, tts_time_out, total_time_out]
     )

     audio_input.stop_recording(
          process_interaction,
          inputs=[audio_input, text_input, chatbot],
          outputs=[chatbot, audio_output, text_input, asr_time_out, llm_time_out, tts_time_out, total_time_out]
     )
     
     clear_btn.click(lambda: ([], None, "", "", "", "", ""), None, [chatbot, audio_output, asr_time_out, llm_time_out, tts_time_out, total_time_out])
     
if __name__ == "__main__":
     demo.launch(theme=gr.themes.Soft())