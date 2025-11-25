import json
import os
from vosk import Model, KaldiRecognizer

class STTService:
    def __init__(self, model_path="models/vosk-model-small-tr-0.3"):
        self.model_path = model_path
        self.model = None
        self.recognizer = None
        self.load_model()

    def load_model(self):
        if not os.path.exists(self.model_path):
            print(f"UYARI: Vosk modeli bulunamadı: {self.model_path}")
            print("Lütfen README.md dosyasındaki talimatları izleyin.")
            return

        try:
            self.model = Model(self.model_path)
            self.recognizer = KaldiRecognizer(self.model, 16000)
            print("Vosk modeli başarıyla yüklendi.")
        except Exception as e:
            print(f"Vosk modeli yüklenirken hata: {e}")

    def process_audio(self, data):
        """Ses verisini işle ve metin döndür"""
        if not self.recognizer:
            return None

        if self.recognizer.AcceptWaveform(data):
            result = json.loads(self.recognizer.Result())
            return result.get("text", "")
        else:
            # Partial result (isteğe bağlı kullanılabilir)
            # partial = json.loads(self.recognizer.PartialResult())
            return None
