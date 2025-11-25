import os
import subprocess
import pygame
import time

class TTSService:
    def __init__(self, model_path="models/piper-tr/tr_TR-dfki-medium.onnx", piper_path="piper"):
        """
        model_path: .onnx model dosyasının yolu
        piper_path: piper executable yolu (sistem yolundaysa sadece 'piper')
        """
        self.model_path = model_path
        self.piper_path = piper_path
        
        # Pygame mixer başlat
        try:
            pygame.mixer.init()
        except Exception as e:
            print(f"Ses sistemi başlatılamadı: {e}")

    def speak(self, text):
        """Metni sese çevir ve çal"""
        if not text:
            return

        output_file = "temp_speech.wav"
        
        # Piper komutunu oluştur
        # Not: Bu basit bir implementation. Gerçekte piper-tts python paketini veya daha sağlam bir subprocess yapısını kullanabiliriz.
        # Windows'ta piper.exe kullanımı varsayılmıştır.
        
        # Eğer model dosyası yoksa uyarı ver (Demo için es geçiyoruz, print atıyoruz)
        # if not os.path.exists(self.model_path):
        #     print("TTS Modeli bulunamadı!")
        #     return

        try:
            # Komut satırı: echo "text" | piper --model model.onnx --output_file output.wav
            # Windows powershell uyumlu komut gerekebilir veya stdin pipe.
            
            cmd = [self.piper_path, "--model", self.model_path, "--output_file", output_file]
            
            process = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            stdout, stderr = process.communicate(input=text.encode('utf-8'))
            
            if process.returncode == 0:
                self.play_audio(output_file)
            else:
                print(f"TTS Hatası: {stderr.decode('utf-8')}")
                
        except FileNotFoundError:
            print("Piper bulunamadı. Lütfen piper'ı kurun veya yola ekleyin.")
        except Exception as e:
            print(f"TTS Beklenmeyen Hata: {e}")

    def play_audio(self, file_path):
        """Ses dosyasını çal"""
        try:
            pygame.mixer.music.load(file_path)
            pygame.mixer.music.play()
            while pygame.mixer.music.get_busy():
                pygame.time.Clock().tick(10)
        except Exception as e:
            print(f"Ses çalma hatası: {e}")
