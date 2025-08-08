import sounddevice as sd
import queue
import vosk
import json
import time
import pyttsx3
import cohere

# إعداد المحادثة
co = cohere.Client("YOUR_API_KEA")  # مفتاحك
model = vosk.Model("vosk-model-small-en-us-0.15")
q = queue.Queue()

engine = pyttsx3.init()
engine.setProperty('rate', 150)  # سرعة الصوت

def callback(indata, frames, time, status):
    q.put(bytes(indata))

def get_reply(text):
    response = co.generate(
        model="command-r-plus",
        prompt=text,
        max_tokens=100,
        temperature=0.5
    )
    return response.generations[0].text.strip()

# بدء المحادثة داخل حلقة
while True:
    print("🎙 تكلم الآن (20 ثانية)...")

    with sd.RawInputStream(samplerate=16000, blocksize=8000, dtype='int16',
                           channels=1, callback=callback):
        rec = vosk.KaldiRecognizer(model, 16000)
        start_time = time.time()

        while time.time() - start_time < 20:  # مدة التسجيل
            data = q.get()
            if rec.AcceptWaveform(data):
                result = json.loads(rec.Result())
                user_text = result.get("text", "")
                if user_text:
                    print("🗣 أنت قلت:", user_text)
                    reply = get_reply(user_text)
                    print("🤖 الرد:", reply)

                    engine.stop()
                    engine.say(reply)
                    engine.runAndWait()
                    break
        else:
            print("❌ ما تم التعرف على أي كلام.")

    again = input("\n🔁 تبين تسجيلين مرة ثانية؟ (y/n): ")
    if again.lower() != 'y':
        print("👋 تم إيقاف البرنامج.")
        break