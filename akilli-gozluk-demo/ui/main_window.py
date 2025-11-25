import cv2
import numpy as np
from PyQt5.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
                             QLabel, QPushButton, QTextEdit, QGroupBox, QSizePolicy)
from PyQt5.QtCore import Qt, pyqtSlot, QTimer
from PyQt5.QtGui import QImage, QPixmap, QIcon

from ui.styles import DARK_THEME

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("AKILLI GÖZLÜK DEMO - Canlı Sesli Asistan v1.0")
        self.setGeometry(100, 100, 1000, 700)
        self.setStyleSheet(DARK_THEME)

        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)
        
        self.layout = QHBoxLayout(self.central_widget)
        
        self.init_ui()
        
    def init_ui(self):
        # Sol Panel: Kamera ve Kontroller
        left_panel = QVBoxLayout()
        
        # Kamera Alanı
        self.camera_group = QGroupBox("Canlı Kamera Akışı")
        camera_layout = QVBoxLayout()
        self.video_label = QLabel("Kamera Kapalı")
        self.video_label.setAlignment(Qt.AlignCenter)
        self.video_label.setStyleSheet("background-color: black; color: white;")
        self.video_label.setMinimumSize(640, 480)
        self.video_label.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        camera_layout.addWidget(self.video_label)
        self.camera_group.setLayout(camera_layout)
        left_panel.addWidget(self.camera_group, stretch=2)
        
        # Kontroller
        controls_group = QGroupBox("Kontroller")
        controls_layout = QHBoxLayout()
        
        self.btn_live = QPushButton("🔴 Canlı Asistan")
        self.btn_live.setCheckable(True)
        
        self.btn_freeze = QPushButton("📸 Freeze")
        self.btn_freeze.setCheckable(True)
        
        self.btn_reset = QPushButton("🔄 Sıfırla")
        
        controls_layout.addWidget(self.btn_live)
        controls_layout.addWidget(self.btn_freeze)
        controls_layout.addWidget(self.btn_reset)
        controls_group.setLayout(controls_layout)
        left_panel.addWidget(controls_group)
        
        # Durum Çubuğu
        self.status_label = QLabel("Durum: Hazır")
        self.status_label.setObjectName("statusLabel")
        left_panel.addWidget(self.status_label)
        
        self.layout.addLayout(left_panel, stretch=2)
        
        # Sağ Panel: Konuşma Geçmişi
        right_panel = QVBoxLayout()
        
        history_group = QGroupBox("Konuşma Geçmişi")
        history_layout = QVBoxLayout()
        self.history_display = QTextEdit()
        self.history_display.setReadOnly(True)
        history_layout.addWidget(self.history_display)
        history_group.setLayout(history_layout)
        right_panel.addWidget(history_group, stretch=3)
        
        # Konuş Butonu (Büyük)
        self.btn_speak = QPushButton("🎤 KONUŞ (Space)")
        self.btn_speak.setObjectName("recordButton")
        self.btn_speak.setCheckable(True)
        self.btn_speak.setFixedHeight(60)
        right_panel.addWidget(self.btn_speak)
        
        self.layout.addLayout(right_panel, stretch=1)

    @pyqtSlot(np.ndarray)
    def update_video_feed(self, frame):
        """Kamera görüntüsünü güncelle"""
        h, w, ch = frame.shape
        bytes_per_line = ch * w
        convert_to_Qt_format = QImage(frame.data, w, h, bytes_per_line, QImage.Format_RGB888)
        p = convert_to_Qt_format.scaled(self.video_label.width(), self.video_label.height(), Qt.KeepAspectRatio)
        self.video_label.setPixmap(QPixmap.fromImage(p))

    def append_message(self, role, text):
        """Mesajı ekrana yaz"""
        color = "#00aaff" if role == "Kullanıcı" else "#00ff88"
        timestamp = "Now" # Gerçek zaman eklenebilir
        
        html = f"""
        <div style="margin-bottom: 10px;">
            <span style="color: #888; font-size: 10px;">{timestamp}</span><br>
            <strong style="color: {color};">{role}:</strong> 
            <span style="color: #eee;">{text}</span>
        </div>
        """
        self.history_display.append(html)
        # Scroll to bottom
        sb = self.history_display.verticalScrollBar()
        sb.setValue(sb.maximum())

    def set_status(self, text):
        self.status_label.setText(f"Durum: {text}")
