import whisper
import os

model = whisper.load_model("base")


async def transcribe_audio(audio_path: str) -> str:
    if not os.path.exists(audio_path):
        return "Audio file not found."

    result = model.transcribe(audio_path)
    transcript = result["text"].strip()

    return transcript if transcript else "Could not transcribe. Please try again."