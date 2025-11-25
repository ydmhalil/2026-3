import sounddevice as sd
import numpy as np
import queue

class AudioRecorder:
    def __init__(self, sample_rate=16000):
        self.sample_rate = sample_rate
        self.audio_queue = queue.Queue()
        self.running = False
        self.stream = None

    def callback(self, indata, frames, time, status):
        """Ses verisi geldiğinde çağrılır"""
        if status:
            print(status)
        self.audio_queue.put(bytes(indata))

    def start(self):
        """Kaydı başlat"""
        self.running = True
        self.stream = sd.RawInputStream(
            samplerate=self.sample_rate, 
            blocksize=8000, 
            dtype='int16',
            channels=1, 
            callback=self.callback
        )
        self.stream.start()

    def stop(self):
        """Kaydı durdur"""
        self.running = False
        if self.stream:
            self.stream.stop()
            self.stream.close()
            self.stream = None

    def get_data(self):
        """Queue'dan veri al (bloklayıcı değil)"""
        try:
            return self.audio_queue.get_nowait()
        except queue.Empty:
            return None
