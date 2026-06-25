from faster_whisper import WhisperModel

model = WhisperModel(
    "small",
    device="cuda",
    compute_type="float16"
)

segments, info = model.transcribe("audio.mp3")

print("Language:", info.language)

for segment in segments:
    print(segment.text)