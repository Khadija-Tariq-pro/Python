import tkinter as tk
import azure.cognitiveservices.speech as speechsdk

# Azure credentials
speech_key = "375IEf6yOMAkAjysiFQK239taV92TEIok890TEuM8qUr9AOXauK8JQQJ99BIACYeBjFXJ3w3AAAYACOGczk3"
service_region = "eastus"

def speak_text():
    text = entry.get()
    if not text.strip():
        output_label.config(text="⚠️ Please enter some text")
        return

    speech_config = speechsdk.SpeechConfig(subscription=speech_key, region=service_region)
    speech_config.speech_synthesis_voice_name = "en-US-AvaMultilingualNeural"

    # Use the default speaker as audio output
    speech_synthesizer = speechsdk.SpeechSynthesizer(speech_config=speech_config)

    result = speech_synthesizer.speak_text_async(text).get()

    if result.reason == speechsdk.ResultReason.SynthesizingAudioCompleted:
        output_label.config(text=f"✅ Speech synthesized for: {text}")
    elif result.reason == speechsdk.ResultReason.Canceled:
        cancellation_details = result.cancellation_details
        output_label.config(text=f"❌ Canceled: {cancellation_details.reason}")
        if cancellation_details.reason == speechsdk.CancellationReason.Error:
            output_label.config(text=f"❌ Error: {cancellation_details.error_details}")

# ---------------- Tkinter UI ----------------
root = tk.Tk()
root.title("Azure Speech Synthesizer")
root.geometry("400x200")

label = tk.Label(root, text="Enter text to synthesize:", font=("Arial", 12))
label.pack(pady=10)

entry = tk.Entry(root, width=40, font=("Arial", 12))
entry.pack(pady=5)

speak_button = tk.Button(root, text="🔊 Speak", command=speak_text, font=("Arial", 12))
speak_button.pack(pady=10)

output_label = tk.Label(root, text="", font=("Arial", 10), fg="blue")
output_label.pack(pady=5)

root.mainloop()
