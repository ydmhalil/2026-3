import sys
import threading
import time
from PyQt5.QtWidgets import QApplication
from PyQt5.QtCore import QObject, pyqtSignal, Qt

from ui.main_window import MainWindow
from modules.camera import LiveCameraThread
from modules.audio import AudioRecorder
from modules.stt import STTService
from modules.llm import LLMService
from modules.tts import TTSService

class AIWorker(QObject):
    """AI İşlemlerini arka planda yapan worker"""
    finished = pyqtSignal(str, str) # user_text, ai_response
    error = pyqtSignal(str)
    
    def __init__(self, stt, llm, tts):
        super().__init__()
        self.stt = stt
        self.llm = llm
        self.tts = tts
        self.history = []

    def process(self, audio_data, frame):
        try:
            # 1. STT
            print("STT İşleniyor...")
            text = self.stt.process_audio(audio_data)
            if not text:
                self.error.emit("Ses anlaşılamadı.")
                return

            print(f"Kullanıcı: {text}")
            
            # 2. LLM
            print("LLM İşleniyor...")
            response = self.llm.generate_response(text, frame, self.history)
            print(f"AI: {response}")
            
            # History güncelle
            self.history.append({'user': text, 'assistant': response})
            if len(self.history) > 10:
                self.history.pop(0)

            # 3. TTS
            print("TTS İşleniyor...")
            # TTS'i burada çağırırsak UI thread bloklanmaz ama ses çalarken diğer işlemler bekleyebilir.
            # Piper subprocess olduğu için nispeten güvenli.
            self.tts.speak(response)
            
            self.finished.emit(text, response)
            
        except Exception as e:
            self.error.emit(str(e))

class AppController:
    def __init__(self):
        self.app = QApplication(sys.argv)
        self.window = MainWindow()
        
        # Modülleri başlat
        self.camera_thread = LiveCameraThread()
        self.audio_recorder = AudioRecorder()
        self.stt_service = STTService()
        self.llm_service = LLMService()
        self.tts_service = TTSService()
        
        self.ai_worker = AIWorker(self.stt_service, self.llm_service, self.tts_service)
        
        self.is_listening = False
        self.last_frame = None
        
        self.setup_connections()
        self.window.show()

    def setup_connections(self):
        # Kamera -> UI
        self.camera_thread.frame_captured.connect(self.window.update_video_feed)
        self.camera_thread.frame_captured.connect(self.update_last_frame)
        
        # Butonlar
        self.window.btn_live.clicked.connect(self.toggle_camera)
        self.window.btn_speak.clicked.connect(self.toggle_listening)
        self.window.btn_reset.clicked.connect(self.reset_conversation)
        
        # AI Worker Sinyalleri
        self.ai_worker.finished.connect(self.on_ai_finished)
        self.ai_worker.error.connect(self.on_ai_error)
        
        # Klavye Kısayolları (Global event filter veya window override gerekebilir, 
        # şimdilik window üzerinden handle ediyoruz)
        # MainWindow'a keyPressEvent ekleyebilirdik ama burada logic ayırmak daha temiz.
        # Basitlik için MainWindow'da sinyal tanımlayıp buraya bağlayabiliriz.
        # Şimdilik buton odaklı gidiyoruz.

    def update_last_frame(self, frame):
        self.last_frame = frame

    def toggle_camera(self, checked):
        if checked:
            self.camera_thread.start()
            self.window.set_status("Kamera Açık")
            self.window.btn_live.setText("🔴 CANLI AÇIK")
        else:
            self.camera_thread.stop()
            self.window.set_status("Kamera Kapalı")
            self.window.btn_live.setText("🔴 Canlı Asistan")

    def toggle_listening(self, checked):
        if checked:
            self.start_listening()
        else:
            self.stop_listening()

    def start_listening(self):
        print("Dinlemeye başlandı...")
        self.is_listening = True
        self.audio_recorder.start()
        self.window.set_status("🎤 Dinliyor...")
        self.window.btn_speak.setText("🛑 Durdur")
        self.window.btn_speak.setChecked(True)

    def stop_listening(self):
        print("Dinleme durduruldu, işleniyor...")
        self.is_listening = False
        self.audio_recorder.stop()
        self.window.set_status("🟡 İşleniyor...")
        self.window.btn_speak.setText("🎤 KONUŞ (Space)")
        self.window.btn_speak.setChecked(False)
        
        # Ses verisini al ve işle
        # Not: Gerçek zamanlı streaming yerine "bas-konuş-bırak" mantığı (batch processing)
        # daha güvenilir bir demo sağlar. Streaming STT daha karmaşık.
        # Burada queue'daki tüm veriyi birleştirip işleyeceğiz.
        
        audio_data = b""
        while True:
            chunk = self.audio_recorder.get_data()
            if chunk is None:
                break
            audio_data += chunk
            
        # AI işlemini ayrı thread'de başlat
        if len(audio_data) > 0:
            threading.Thread(target=self.ai_worker.process, args=(audio_data, self.last_frame)).start()
        else:
            self.window.set_status("Ses alınamadı")

    def on_ai_finished(self, user_text, ai_response):
        self.window.append_message("Kullanıcı", user_text)
        self.window.append_message("Asistan", ai_response)
        self.window.set_status("Hazır")

    def on_ai_error(self, error_msg):
        print(f"Hata: {error_msg}")
        self.window.set_status(f"Hata: {error_msg}")

    def reset_conversation(self):
        self.ai_worker.history = []
        self.window.history_display.clear()
        self.window.set_status("Sıfırlandı")

    def run(self):
        sys.exit(self.app.exec_())

if __name__ == "__main__":
    controller = AppController()
    controller.run()
