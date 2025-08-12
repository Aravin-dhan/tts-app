# Main application file for the TTS GUI
import tkinter as tk
from tkinter import ttk
from TTS.api import TTS
from mimic3_tts import Mimic3
import stable_audio_open
import tortoise.api as tortoise
from chatterbot import ChatBot
from chatterbot.trainers import ChatterBotCorpusTrainer
import config
class TTSApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("TTS Application")
        self.geometry("800x600")

        # Create the main notebook
        self.notebook = ttk.Notebook(self)
        self.notebook.pack(pady=10, padx=10, fill="both", expand=True)

        # Create the frames for each TTS engine
        self.coqui_frame = ttk.Frame(self.notebook, width=800, height=600)
        self.mozilla_frame = ttk.Frame(self.notebook, width=800, height=600)
        self.mimic3_frame = ttk.Frame(self.notebook, width=800, height=600)
        self.stable_audio_frame = ttk.Frame(self.notebook, width=800, height=600)
        self.tortoise_frame = ttk.Frame(self.notebook, width=800, height=600)
        self.chatbot_frame = ttk.Frame(self.notebook, width=800, height=600)
        self.api_keys_frame = ttk.Frame(self.notebook, width=800, height=600)

        self.notebook.add(self.coqui_frame, text="Coqui TTS")
        self.notebook.add(self.mozilla_frame, text="Mozilla TTS")
        self.notebook.add(self.mimic3_frame, text="Mycroft Mimic 3")
        self.notebook.add(self.stable_audio_frame, text="Stable Audio Open")
        self.notebook.add(self.tortoise_frame, text="Tortoise TTS")
        self.notebook.add(self.chatbot_frame, text="AI Chatbot")
        self.notebook.add(self.api_keys_frame, text="API Keys")

        # Add Coqui TTS components
        self.coqui_text_label = ttk.Label(self.coqui_frame, text="Text:")
        self.coqui_text_label.grid(row=0, column=0, padx=10, pady=10)
        self.coqui_text_entry = ttk.Entry(self.coqui_frame, width=50)
        self.coqui_text_entry.grid(row=0, column=1, padx=10, pady=10)

        self.coqui_model_label = ttk.Label(self.coqui_frame, text="Model:")
        self.coqui_model_label.grid(row=1, column=0, padx=10, pady=10)
        self.coqui_model_combobox = ttk.Combobox(self.coqui_frame, width=47)
        self.coqui_model_combobox.grid(row=1, column=1, padx=10, pady=10)

        self.coqui_generate_button = ttk.Button(self.coqui_frame, text="Generate")
        self.coqui_generate_button.grid(row=2, column=1, padx=10, pady=10)
        self.coqui_generate_button["command"] = self.generate_coqui_tts

        # Populate Coqui TTS models
        self.coqui_tts_models = TTS().list_models()
        self.coqui_model_combobox["values"] = self.coqui_tts_models

    def generate_coqui_tts(self):
        text = self.coqui_text_entry.get()
        model_name = self.coqui_model_combobox.get()
        if text and model_name:
            tts = TTS(model_name)
            tts.tts_to_file(text=text, file_path="output.wav")

        # Add Mozilla TTS components
        self.mozilla_text_label = ttk.Label(self.mozilla_frame, text="Text:")
        self.mozilla_text_label.grid(row=0, column=0, padx=10, pady=10)
        self.mozilla_text_entry = ttk.Entry(self.mozilla_frame, width=50)
        self.mozilla_text_entry.grid(row=0, column=1, padx=10, pady=10)

        self.mozilla_model_label = ttk.Label(self.mozilla_frame, text="Model:")
        self.mozilla_model_label.grid(row=1, column=0, padx=10, pady=10)
        self.mozilla_model_combobox = ttk.Combobox(self.mozilla_frame, width=47)
        self.mozilla_model_combobox.grid(row=1, column=1, padx=10, pady=10)

        self.mozilla_generate_button = ttk.Button(self.mozilla_frame, text="Generate")
        self.mozilla_generate_button.grid(row=2, column=1, padx=10, pady=10)
        self.mozilla_generate_button["command"] = self.generate_mozilla_tts

        # Populate Mozilla TTS models
        self.mozilla_tts_models = [model for model in self.coqui_tts_models if "tts_models/en/ljspeech/tacotron2-DDC" in model]
        self.mozilla_model_combobox["values"] = self.mozilla_tts_models

    def generate_mozilla_tts(self):
        text = self.mozilla_text_entry.get()
        model_name = self.mozilla_model_combobox.get()
        if text and model_name:
            tts = TTS(model_name)
            tts.tts_to_file(text=text, file_path="output.wav")

        # Add Mycroft Mimic 3 components
        self.mimic3_text_label = ttk.Label(self.mimic3_frame, text="Text:")
        self.mimic3_text_label.grid(row=0, column=0, padx=10, pady=10)
        self.mimic3_text_entry = ttk.Entry(self.mimic3_frame, width=50)
        self.mimic3_text_entry.grid(row=0, column=1, padx=10, pady=10)

        self.mimic3_voice_label = ttk.Label(self.mimic3_frame, text="Voice:")
        self.mimic3_voice_label.grid(row=1, column=0, padx=10, pady=10)
        self.mimic3_voice_combobox = ttk.Combobox(self.mimic3_frame, width=47)
        self.mimic3_voice_combobox.grid(row=1, column=1, padx=10, pady=10)

        self.mimic3_generate_button = ttk.Button(self.mimic3_frame, text="Generate")
        self.mimic3_generate_button.grid(row=2, column=1, padx=10, pady=10)
        self.mimic3_generate_button["command"] = self.generate_mimic3_tts

        # Populate Mycroft Mimic 3 voices
        self.mimic3 = Mimic3()
        self.mimic3_voices = self.mimic3.voices
        self.mimic3_voice_combobox["values"] = self.mimic3_voices

    def generate_mimic3_tts(self):
        text = self.mimic3_text_entry.get()
        voice = self.mimic3_voice_combobox.get()
        if text and voice:
            self.mimic3.tts_to_file(text=text, voice=voice, file_path="output.wav")

        # Add Stable Audio Open components
        self.stable_audio_text_label = ttk.Label(self.stable_audio_frame, text="Text:")
        self.stable_audio_text_label.grid(row=0, column=0, padx=10, pady=10)
        self.stable_audio_text_entry = ttk.Entry(self.stable_audio_frame, width=50)
        self.stable_audio_text_entry.grid(row=0, column=1, padx=10, pady=10)

        self.stable_audio_generate_button = ttk.Button(self.stable_audio_frame, text="Generate")
        self.stable_audio_generate_button.grid(row=1, column=1, padx=10, pady=10)
        self.stable_audio_generate_button["command"] = self.generate_stable_audio_open_tts

    def generate_stable_audio_open_tts(self):
        text = self.stable_audio_text_entry.get()
        if text:
            model, tokenizer = stable_audio_open.load_model()
            audio = stable_audio_open.generate_audio(model, tokenizer, text)
            stable_audio_open.save_audio(audio, "output.wav")

        # Add Tortoise TTS components
        self.tortoise_text_label = ttk.Label(self.tortoise_frame, text="Text:")
        self.tortoise_text_label.grid(row=0, column=0, padx=10, pady=10)
        self.tortoise_text_entry = ttk.Entry(self.tortoise_frame, width=50)
        self.tortoise_text_entry.grid(row=0, column=1, padx=10, pady=10)

        self.tortoise_voice_label = ttk.Label(self.tortoise_frame, text="Voice:")
        self.tortoise_voice_label.grid(row=1, column=0, padx=10, pady=10)
        self.tortoise_voice_combobox = ttk.Combobox(self.tortoise_frame, width=47)
        self.tortoise_voice_combobox.grid(row=1, column=1, padx=10, pady=10)

        self.tortoise_generate_button = ttk.Button(self.tortoise_frame, text="Generate")
        self.tortoise_generate_button.grid(row=2, column=1, padx=10, pady=10)
        self.tortoise_generate_button["command"] = self.generate_tortoise_tts

        # Populate Tortoise TTS voices
        self.tortoise_voices = tortoise.list_voices()
        self.tortoise_voice_combobox["values"] = self.tortoise_voices

    def generate_tortoise_tts(self):
        text = self.tortoise_text_entry.get()
        voice = self.tortoise_voice_combobox.get()
        if text and voice:
            tts = tortoise.TTS()
            tts.tts_to_file(text=text, voice=voice, file_path="output.wav")

        # Add AI Chatbot components
        self.chatbot_text = tk.Text(self.chatbot_frame, height=20, width=80)
        self.chatbot_text.grid(row=0, column=0, padx=10, pady=10)
        self.chatbot_entry = ttk.Entry(self.chatbot_frame, width=80)
        self.chatbot_entry.grid(row=1, column=0, padx=10, pady=10)
        self.chatbot_send_button = ttk.Button(self.chatbot_frame, text="Send")
        self.chatbot_send_button.grid(row=1, column=1, padx=10, pady=10)
        self.chatbot_send_button["command"] = self.send_message

        # Initialize and train the chatbot
        self.chatbot = ChatBot("TTSBot")
        trainer = ChatterBotCorpusTrainer(self.chatbot)
        trainer.train("chatterbot.corpus.english")

    def send_message(self):
        user_input = self.chatbot_entry.get()
        self.chatbot_text.insert(tk.END, "You: " + user_input + "\n")
        self.chatbot_entry.delete(0, tk.END)
        bot_response = self.chatbot.get_response(user_input)
        self.chatbot_text.insert(tk.END, "Bot: " + str(bot_response) + "\n")

        # Add API key management components
        self.coqui_api_key_label = ttk.Label(self.api_keys_frame, text="Coqui API Key:")
        self.coqui_api_key_label.grid(row=0, column=0, padx=10, pady=10)
        self.coqui_api_key_entry = ttk.Entry(self.api_keys_frame, width=50)
        self.coqui_api_key_entry.grid(row=0, column=1, padx=10, pady=10)
        self.coqui_api_key_entry.insert(0, config.COQUI_API_KEY)

        self.save_api_keys_button = ttk.Button(self.api_keys_frame, text="Save")
        self.save_api_keys_button.grid(row=1, column=1, padx=10, pady=10)
        self.save_api_keys_button["command"] = self.save_api_keys

    def save_api_keys(self):
        with open("config.py", "w") as f:
            f.write(f'COQUI_API_KEY = "{self.coqui_api_key_entry.get()}"')


if __name__ == "__main__":
    app = TTSApp()
    app.mainloop()