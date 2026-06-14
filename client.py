import threading
import numpy as np
import sounddevice as sd
import keyboard
from faster_whisper import WhisperModel
from text_processing import normalize_text

HOTKEY = "ctrl+space"             # tecla toggle
FS     = 16000                    # Whisper espera 16 kHz mono

# "base" = rápido; subir a "small" si falta precisión.
modelo = WhisperModel("medium", device="cpu", compute_type="int8")

grabando = False
frames = []
stream = None

def callback(indata, *_):
    if grabando:
        frames.append(indata.copy())

def transcribir(audio: np.ndarray) -> str:
    segments, _ = modelo.transcribe(audio, language="es", vad_filter=True)
    return " ".join(s.text.strip() for s in segments).strip()

def toggle():
    global grabando, frames, stream
    if not grabando:
        frames = []
        stream = sd.InputStream(samplerate=FS, channels=1,
                                dtype="float32", callback=callback)
        stream.start()
        grabando = True
        print("● grabando…")
    else:
        grabando = False
        stream.stop(); stream.close()
        print("■ transcribiendo…")
        threading.Thread(target=procesar).start()

def procesar():
    if not frames:
        return
    audio = np.concatenate(frames, axis=0).flatten()
    texto = transcribir(audio)
    if not texto:
        return
    texto = normalize_text(texto)
    keyboard.write(texto + " ")
    print("✔", texto)

keyboard.add_hotkey(HOTKEY, toggle)
print(f"Listo. {HOTKEY} para arrancar/parar. Esc para salir.")
keyboard.wait("esc")
