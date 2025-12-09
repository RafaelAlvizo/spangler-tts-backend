import asyncio
import os
from openai import OpenAI
from cyksuid.v2 import ksuid

from common import TEMP_PATH

# Initialize OpenAI client (API key comes from environment variable)
client = OpenAI()


async def openai_text_to_speech(text: str, voice: str = "alloy") -> str:
    # Always build a safe nested path
    file_path = os.path.join(TEMP_PATH, "openai", f"{str(ksuid())}.mp3")

    # ✅ CRITICAL FIX: Ensure ALL parent folders exist before writing
    os.makedirs(os.path.dirname(file_path), exist_ok=True)

    with client.audio.speech.with_streaming_response.create(
        model="gpt-4o-mini-tts",
        voice=voice,
        input=text,
        instructions="""
Accent/Affect: Warm, refined, and gently instructive, reminiscent of a friendly art instructor.
Tone: Calm, encouraging, and articulate, clearly describing each step with patience.
Pacing: Normal speed
Emotion: Cheerful, supportive, and pleasantly enthusiastic; convey genuine enjoyment and appreciation of art/literature.
Pronunciation: Pronounce all the Spanish words in the Mexican accent while keeping the English words in American accent
Personality Affect: Friendly and approachable with a hint of sophistication; speak confidently and reassuringly, guiding users through each step patiently and warmly.
        """,
    ) as response:
        response.stream_to_file(file_path)

    return file_path


if __name__ == "__main__":
    result = asyncio.run(openai_text_to_speech("Hello, world!", "ash"))
    print(result)

    # Optional cleanup for testing
    os.remove(result)
