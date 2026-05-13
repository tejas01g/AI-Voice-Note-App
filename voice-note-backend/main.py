import whisper
import groq
import fastapi

print("Whisper:", whisper.__version__ if hasattr(whisper, '__version__') else "OK")
print("Groq: OK")
print("FastAPI: OK")
print("Sab ready hai!")