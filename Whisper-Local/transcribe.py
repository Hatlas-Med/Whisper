from faster_whisper import WhisperModel

# Modelo: tiny, small, medium, large
model_size = "medium"  
model = WhisperModel(model_size, device="cpu")  # usar "cuda" para usar GPU

audio_file = "Roupa Nova - Whisky a Go-Go.mp3"

print("Iniciando transcrição offline")

segments, info = model.transcribe(
    audio_file,
    language="pt",
    task="transcribe",
    beam_size=5
    )

text = ""
for segment in segments:
    text += segment.text + " "

print("\nTranscrição completa:\n")
print(text.strip())

output_file = "transcricao.txt"
with open(output_file, "w", encoding="utf-8") as f:
    f.write(text.strip())

print("\nDuração do áudio:", info.duration, "segundos")
