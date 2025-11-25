import cv2
import time
import numpy as np
from PyQt5.QtCore import QThread, pyqtSignal

class LiveCameraThread(QThread):
    """Sürekli kamera akışı için thread"""
    frame_captured = pyqtSignal(np.ndarray)
    
    def __init__(self, fps=30):
        """
        fps: saniyede kaç frame. 
        Not: AI için capture hızı ayrı yönetilebilir, bu UI akıcılığı içindir.
        """
        super().__init__()
        self.fps = fps
        self.running = True
        self.latest_frame = None
    
    def run(self):
        """Sürekli döngü - kamera stream"""
        cap = cv2.VideoCapture(0)
        if not cap.isOpened():
            print("Hata: Kamera açılamadı!")
            return

        while self.running:
            ret, frame = cap.read()
            if ret:
                # BGR -> RGB dönüşümü (PyQt için)
                frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                self.latest_frame = frame_rgb
                self.frame_captured.emit(frame_rgb)
            
            # FPS kontrolü
            time.sleep(1.0 / self.fps)
            
        cap.release()
    
    def get_latest_frame(self):
        """En son yakalanan frame'i döndür"""
        return self.latest_frame
    
    def stop(self):
        """Thread'i durdur"""
        self.running = False
        self.wait()
