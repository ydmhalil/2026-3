# 🎯 AKILLI GÖZLÜK DEMO UYGULAMASI - GELİŞTİRME PROMPTU

## 📋 PROJE TANIMI

Görme engelli bireyler için tasarlanmış akıllı gözlük projesinin **PC demo versiyonu**. Bu demo, gerçek gözlük donanımı olmadan projenin tüm özelliklerini test etmek için kullanılacak.

---

## 🎯 YAPAY ZEKA İÇİN PROMPT

```
Sen bir uzman Python geliştiricisisin. Aşağıdaki özelliklere sahip bir "Akıllı Gözlük Demo Uygulaması" geliştirmen gerekiyor:

## PROJE AMAÇI
Görme engelli bireyler için tasarlanmış akıllı gözlük sisteminin PC üzerinde çalışan demo versiyonunu oluştur. Bu demo, gerçek donanım olmadan sistemin tüm özelliklerini test edebilmeyi sağlayacak.

## ⭐ EN ÖNEMLİ ÖZELLİK: CANLI VİDEO ASİSTAN
Kullanıcı kamerayı açtığında, yapay zeka CANLI olarak kameranın gördüklerini sürekli analiz etmeli ve kullanıcının sorularına GERÇEK ZAMANLI cevap vermeli. Bu özellik sistemin kalbidir!

**Nasıl Çalışmalı:**
1. Kullanıcı "Canlı Asistan" modunu aktifleştirir
2. Kamera açılır ve sürekli video akışı başlar
3. Her 2-3 saniyede bir frame yakalanır ve Gemma 2B'ye gönderilir
4. Kullanıcı herhangi bir anda konuşarak soru sorabilir
5. AI, o anki kamera görüntüsüne bakarak cevap verir
6. Kullanıcı sürekli soru sorup cevap alabilir (dialog devam eder)

**Örnek Kullanım:**
```
[Kullanıcı kamerayı açar, masa gösterir]
Kullanıcı: "Önümde ne var?"
AI: "Önünüzde beyaz bir masa var, üzerinde laptop ve kahve fincanı görüyorum."

[Kullanıcı kamerayı hareket ettirir, kapıyı gösterir]
Kullanıcı: "Kapıya ne kadar uzaktayım?"
AI: "Kapı yaklaşık 3-4 metre uzaklıkta görünüyor."

[Kamera hala açık, kullanıcı elini gösterir]
Kullanıcı: "Kaç parmak gösteriyorum?"
AI: "Üç parmak gösteriyorsunuz."
```

## TEKNİK STACK (ZORUNLU)
1. **STT (Speech-to-Text):** Vosk (vosk-api Python paketi)
   - Model: vosk-model-small-tr-0.3 (Türkçe)
   - Offline çalışmalı
   - Gerçek zamanlı mikrofon girişi

2. **LLM (Large Language Model):** Gemma 2B
   - Ollama üzerinden kullan
   - Model: gemma:2b veya gemma2:2b
   - Multimodal: Kamera görüntüsü + metin prompt

3. **TTS (Text-to-Speech):** Piper TTS
   - piper-tts Python paketi
   - Model: tr_TR-dfki-medium veya benzer Türkçe model
   - Offline çalışmalı

## UYGULAMA ÖZELLİKLERİ

### 1. ARAYÜZ (GUI)
- PyQt5 veya Tkinter kullan (tercihen PyQt5)
- Modern, koyu tema (görme engelliler için kontrast)
- Büyük, okunabilir fontlar

**Bileşenler:**
```
┌─────────────────────────────────────────────────┐
│  AKILLI GÖZLÜK DEMO - Canlı Sesli Asistan v1.0 │
├─────────────────────────────────────────────────┤
│                                                  │
│  📹 [Canlı Kamera Akışı - 640x480]              │
│      🔴 CANLI (Frame: 1.2 FPS)                  │
│      [Video stream burada gerçek zamanlı]       │
│                                                  │
├─────────────────────────────────────────────────┤
│  💬 Konuşma Geçmişi:                            │
│  ┌──────────────────────────────────────────┐  │
│  │ 🎤 Kullanıcı: "Önümde ne var?"          │  │
│  │ 🤖 Asistan: "Beyaz masa görüyorum"      │  │
│  │                                          │  │
│  │ 🎤 Kullanıcı: "Üzerinde ne var?"        │  │
│  │ 🤖 Asistan: "Laptop ve kahve fincanı"   │  │
│  └──────────────────────────────────────────┘  │
│                  [Auto-scroll]                   │
├─────────────────────────────────────────────────┤
│  [🔴 Canlı Asistan: AÇIK ✓]                    │
│  [🎤 Konuş (Space)] [⏹️ Durdur] [📸 Freeze]  │
│  [🔄 Sıfırla] [⚙️ Ayarlar] [❌ Çıkış]         │
│                                                  │
│  Durum: 🔴 Dinliyor | Son Frame: 0.8s önce     │
└─────────────────────────────────────────────────┘
```

**2 Ana Mod:**

**🔴 MOD 1: CANLI ASİSTAN (Varsayılan - Ana Özellik)**
- Kamera SÜREKLİ açık ve stream ediyor
- Her 2 saniyede bir frame capture
- Kullanıcı istediği zaman Space'e basıp konuşabilir
- AI son capture edilen frame'e bakarak cevap verir
- Konuşma geçmişi görünür
- Dialog devam eder (context korunur)

**📸 MOD 2: TEK FOTOĞRAF (Opsiyonel)**
- Kullanıcı "Freeze" butonuna basar
- Kamera donduruluyor, tek bir frame
- Kullanıcı soru sorar
- AI sadece o frame'e bakar
- Tekrar canlı moda geçilebilir

### 2. İŞLEV AKIŞI

**⭐ TEMEL SENARYO: CANLI VİDEO ASİSTAN (Ana Özellik)**
```
[Başlangıç]
    ↓
Kamera Thread Başla (sürekli capture, 0.5 FPS)
    ↓
[Frame Buffer] ← Her 2 saniyede yeni frame
    ↓
[Kullanıcı Space'e basar]
    ↓
Mikrofon Aktif → Ses Kaydı → Vosk STT → "Önümde ne var?"
    ↓
[Son Frame + Transkripsiyon] → Gemma 2B
    ↓
Gemma Response → "Beyaz bir masa var..."
    ↓
Piper TTS → Ses Çıkışı → Kullanıcı duyar
    ↓
[Konuşma Geçmişine Ekle]
    ↓
[Kamera stream devam ediyor, kullanıcı tekrar sorabilir]
    ↓
[Loop - Kullanıcı istediği kadar soru sorabilir]
```

**Detaylı Akış:**

1. **Uygulama Başlatma:**
   - Tüm modeller yükle (Vosk, Gemma, Piper)
   - Kamera thread'i başlat (0.5-1 FPS capture)
   - En son frame'i buffer'da tut
   - GUI güncelle (video stream göster)

2. **Kullanıcı Konuşma Başlatır (Space tuşu veya Konuş butonu):**
   - Mikrofon aktif
   - Gerçek zamanlı transkripsiyon (Vosk streaming)
   - Transkripsiyon GUI'de göster
   - 3 saniye sessizlik → otomatik bitir

3. **AI İşleme:**
   - Son capture edilen frame'i al
   - Frame + Transkripsiyon → Gemma 2B
   - Context dahil et (önceki konuşmalar)
   - AI cevabı oluştur

4. **Cevap Verme:**
   - AI cevabı → Piper TTS
   - Ses çıkışı
   - GUI'de konuşma geçmişine ekle
   - Kamera stream devam ediyor

5. **Loop:**
   - Kullanıcı tekrar Space'e basabilir
   - Yeni soru sorabilir
   - AI her seferinde güncel frame'e bakar
   - Dialog devam eder

**SENARYO 2: Tek Fotoğraf Modu (Opsiyonel)**
```
Kullanıcı → [Freeze] → Kamera durdur → Tek frame
         → [Konuş] → Soru sor
         → Gemma 2B (sadece o frame) → Cevap
         → Piper TTS → Ses çıkışı
         → [Canlı moda dön] veya [Tekrar sor]
```

### 3. TEMEL FONKSİYONLAR

**⭐ a) Canlı Kamera Thread (EN ÖNEMLİ)**
```python
class LiveCameraThread(QThread):
    """Sürekli kamera akışı için thread"""
    frame_captured = pyqtSignal(np.ndarray)
    
    def __init__(self, fps=0.5):
        """fps: saniyede kaç frame (0.5 = her 2 saniye)"""
        self.fps = fps
        self.running = True
        self.latest_frame = None
    
    def run(self):
        """Sürekli döngü - kamera stream"""
        cap = cv2.VideoCapture(0)
        while self.running:
            ret, frame = cap.read()
            if ret:
                self.latest_frame = frame
                self.frame_captured.emit(frame)
            time.sleep(1.0 / self.fps)
        cap.release()
    
    def get_latest_frame(self):
        """En son yakalanan frame'i döndür"""
        return self.latest_frame
    
    def stop(self):
        """Thread'i durdur"""
        self.running = False
```

**b) Mikrofon Kaydı ve STT:**
```python
def record_audio_streaming():
    """Mikrofondan CANLI ses yakala (streaming)"""
    # PyAudio veya sounddevice kullan
    # Vosk recognizer ile gerçek zamanlı transkripsiyon
    # Space tuşuna basılınca başla, 3 sn sessizlik veya tekrar Space'e basınca dur
    pass

def transcribe_with_vosk_streaming(audio_stream):
    """Vosk ile CANLI transkripsiyon"""
    # Gerçek zamanlı, kelime kelime göster
    # return: str (tam transkripsiyon)
    pass
```

**c) Frame Buffer Yönetimi:**
```python
class FrameBuffer:
    """Son N frame'i tut"""
    def __init__(self, max_size=10):
        self.frames = deque(maxlen=max_size)
        self.timestamps = deque(maxlen=max_size)
    
    def add_frame(self, frame):
        """Yeni frame ekle"""
        self.frames.append(frame)
        self.timestamps.append(time.time())
    
    def get_latest(self):
        """En son frame'i döndür"""
        if self.frames:
            return self.frames[-1]
        return None
    
    def get_frame_at(self, seconds_ago):
        """N saniye önceki frame'i döndür"""
        pass
```

**d) LLM ile İşleme (Context-Aware):**
```python
def generate_response_with_context(
    text_prompt, 
    current_frame, 
    conversation_history=None
):
    """Gemma 2B ile CONTEXT dahil cevap üret"""
    
    # Konuşma geçmişini ekle
    context = ""
    if conversation_history:
        for msg in conversation_history[-3:]:  # Son 3 mesaj
            context += f"Kullanıcı: {msg['user']}\n"
            context += f"Asistan: {msg['assistant']}\n"
    
    # Frame'i analiz et
    frame_description = analyze_frame(current_frame)
    
    prompt = f"""Sen görme engelli bireylere yardımcı olan bir CANLI sesli asistansın.
Bir kameradan GERÇEK ZAMANLI görüntü alıyorsun.

Önceki Konuşma:
{context}

Şu Anda Gördüklerim:
{frame_description}

Kullanıcının Yeni Sorusu: {text_prompt}

Kısa ve net cevap ver (max 2-3 cümle). Kullanıcı seninle sürekli konuşuyor, 
bu yüzden doğal ve akıcı ol.
"""
    
    # Ollama API'ye gönder
    # return: str (AI cevabı)
    pass

def analyze_frame(frame):
    """Frame'i Gemma 2B ile analiz et"""
    # Gemma'nın vision capability'si varsa direkt kullan
    # Yoksa basit bir caption oluştur
    # return: str (görüntü açıklaması)
    pass
```

**e) TTS ile Seslendirme:**
```python
def speak_response(text):
    """Piper TTS ile metni seslendir"""
    # Piper ile ses üret
    # Ses dosyasını çal (pygame veya playsound)
    # Asenkron çal ki GUI bloklanmasın
    pass
```

**f) Konuşma Geçmişi Yönetimi:**
```python
class ConversationHistory:
    """Tüm konuşmayı hafızada tut"""
    def __init__(self, max_history=20):
        self.history = []
        self.max_history = max_history
    
    def add_exchange(self, user_text, assistant_text, frame=None):
        """Yeni soru-cevap ekle"""
        self.history.append({
            'user': user_text,
            'assistant': assistant_text,
            'timestamp': time.time(),
            'frame': frame  # Opsiyonel: frame'i de sakla
        })
        
        # Limit aşarsa eski mesajları sil
        if len(self.history) > self.max_history:
            self.history = self.history[-self.max_history:]
    
    def get_context(self, last_n=5):
        """Son N mesajı döndür"""
        return self.history[-last_n:]
    
    def clear(self):
        """Tüm geçmişi sil"""
        self.history = []
```

### 4. KULLANICI DENEYİMİ

**Butonlar ve İşlevleri:**

1. **🔴 Canlı Asistan (Toggle):**
   - İlk tıkla → Kamera thread başla, sürekli capture
   - Video stream ekranda görünür (gerçek zamanlı)
   - Buton: "🟢 CANLI AÇIK" gösterir
   - Tekrar tıkla → Kamera durdur, stream kapan
   - Her açılışta yeni oturum başlar

2. **🎤 Konuş (Space tuşu veya buton):**
   - Mikrofon aktif → Kırmızı pulse animasyon
   - Gerçek zamanlı transkripsiyon göster (kelime kelime)
   - GUI'de "🔴 Dinliyor..." göster
   - 3 saniye sessizlik → otomatik dur
   - Tekrar Space → zorla durdur
   - Son frame + transkripsiyon → Gemma 2B
   - Cevap → TTS → Hoparlör

3. **📸 Freeze (Dondur):**
   - Canlı stream'i durdur
   - O anki frame'i dondur
   - Kullanıcı sorusunu sadece bu frame için sor
   - Tekrar "Canlı Asistan" → stream devam

4. **⏹️ Durdur:**
   - Kaydı zorla durdur
   - Eğer TTS konuşuyorsa sustur
   - Kamera açıksa açık kalır

5. **🔄 Sıfırla:**
   - Konuşma geçmişini temizle
   - Kamera stream devam eder
   - Yeni dialog başlat

6. **⚙️ Ayarlar:**
   - FPS ayarı (0.3-2 FPS arası)
   - Mikrofon seçimi
   - Kamera seçimi
   - Ses çıkış cihazı
   - TTS hız ayarı
   - Konuşma geçmişi boyutu
   - Frame buffer boyutu

7. **❌ Çıkış:**
   - Kamera thread'ini durdur
   - Tüm kaynakları serbest bırak
   - Uygulamayı kapat

**Klavye Kısayolları:**
- `Space` → Konuşmaya başla/bitir
- `Ctrl+L` → Canlı Asistan aç/kapat
- `Ctrl+F` → Freeze
- `Ctrl+R` → Sıfırla
- `Esc` → Durdur
- `Ctrl+Q` → Çıkış

### 5. GÖRSELLEŞTİRME

**Durum Göstergeleri:**
- 🔴 Canlı Asistan Aktif (Kamera stream açık)
- 🟢 Hazır (Bekliyor, kamera kapalı)
- 🎤 Dinliyor (Mikrofon aktif)
- 🟡 İşleniyor (AI düşünüyor)
- 🔵 Konuşuyor (TTS aktif)
- ⏸️ Donduruldu (Freeze mode)

**Animasyonlar:**
- **Video Stream:** Sürekli güncellenen kamera görüntüsü
- **Frame Indicator:** "Son frame: 0.8s önce" (gerçek zamanlı)
- **Mikrofon:** Dalga animasyonu (ses seviyesi göster)
- **AI Processing:** Dönen yükleme ikonun
- **TTS:** Konuşma dalgaları (ses çıkışı sırasında)

**Video Stream Gösterimi:**
```
┌────────────────────────────┐
│    🔴 CANLI - Frame 1.2s   │
│  ┌──────────────────────┐  │
│  │                      │  │
│  │  [Canlı Kamera       │  │
│  │   Görüntüsü]         │  │
│  │                      │  │
│  │  640x480 @ 0.5 FPS   │  │
│  │                      │  │
│  └──────────────────────┘  │
│    FPS: 0.5 | Buffer: 3    │
└────────────────────────────┘
```

**Konuşma Bubble'ları:**
```
┌──────────────────────────────┐
│ 15:30:45                     │
│ 🎤 Önümde ne var?           │
│                              │
│ 🤖 Önünüzde beyaz bir masa  │
│    var, üzerinde laptop ve   │
│    kahve fincanı görüyorum.  │
├──────────────────────────────┤
│ 15:30:52                     │
│ 🎤 Kapıya ne kadar uzaktayım?│
│                              │
│ 🤖 Kapı yaklaşık 3-4 metre  │
│    uzaklıkta görünüyor.      │
└──────────────────────────────┘
```

### 6. HATA YÖNETİMİ

Aşağıdaki hataları yakala ve kullanıcıya göster:
- Mikrofon bulunamadı
- Kamera bulunamadı
- Vosk modeli yüklenmedi
- Ollama çalışmıyor
- Piper modeli bulunamadı
- İnternet yok (gerekli değil ama bildir)

### 7. LOGLama

Terminal/console'a şunları yazdır:
```
[2025-11-24 15:30:45] [INFO] Vosk modeli yüklendi
[2025-11-24 15:30:46] [INFO] Gemma 2B hazır (Ollama)
[2025-11-24 15:30:47] [INFO] Piper TTS yüklendi
[2025-11-24 15:30:48] [INFO] Sistem hazır! ✅

[2025-11-24 15:31:00] [MIC] Kayıt başladı...
[2025-11-24 15:31:03] [STT] "önümde ne var"
[2025-11-24 15:31:04] [LLM] Gemma 2B'ye gönderildi
[2025-11-24 15:31:07] [LLM] "Önünüzde bir masa var..."
[2025-11-24 15:31:08] [TTS] Seslendirme başladı
[2025-11-24 15:31:11] [TTS] Tamamlandı ✅
```

## GEREKSİNİMLER (requirements.txt)

```txt
# Core
vosk==0.3.45
ollama==0.1.6
piper-tts==1.2.0

# GUI
PyQt5==5.15.9
pyqtgraph==0.13.3

# Audio
pyaudio==0.2.14
sounddevice==0.4.6
soundfile==0.12.1
pygame==2.5.2

# Camera
opencv-python==4.8.1.78
Pillow==10.1.0

# Utilities
numpy==1.24.3
requests==2.31.0
```

## KURULUM TALİMATLARI

Uygulamanın başında bir README.md dosyası oluştur:

```markdown
# Akıllı Gözlük Demo - Kurulum

## 1. Gereksinimler
- Python 3.9+
- Mikrofon
- Webcam (opsiyonel)
- 4GB RAM
- 2GB boş disk

## 2. Ollama Kurulumu
```bash
# Linux/Mac
curl -fsSL https://ollama.com/install.sh | sh

# Windows
# https://ollama.com/download adresinden indir
```

## 3. Model İndirme
```bash
# Gemma 2B
ollama pull gemma:2b

# Vosk Türkçe
mkdir models
cd models
wget https://alphacephei.com/vosk/models/vosk-model-small-tr-0.3.zip
unzip vosk-model-small-tr-0.3.zip

# Piper Türkçe
# Otomatik indirilecek veya manuel:
# https://huggingface.co/rhasspy/piper-voices
```

## 4. Uygulamayı Çalıştır
```bash
pip install -r requirements.txt
python main.py
```
```

## DOSYA YAPISI

```
akilli-gozluk-demo/
│
├── main.py                 # Ana uygulama
├── requirements.txt        # Bağımlılıklar
├── README.md              # Kurulum talimatları
│
├── modules/
│   ├── __init__.py
│   ├── stt.py             # Vosk STT modülü
│   ├── llm.py             # Gemma LLM modülü
│   ├── tts.py             # Piper TTS modülü
│   ├── camera.py          # Kamera modülü
│   └── audio.py           # Ses yakalama
│
├── ui/
│   ├── __init__.py
│   ├── main_window.py     # Ana pencere
│   └── styles.py          # PyQt stilleri
│
├── models/                # İndirilecek modeller
│   ├── vosk-model-small-tr-0.3/
│   └── piper-tr/
│
├── assets/
│   ├── icons/            # UI ikonları
│   └── sounds/           # Bildirim sesleri
│
└── logs/
    └── app.log           # Log dosyası
```

## ÖNEMLİ NOTLAR

1. **Offline Çalışma:** Tüm modeller yerel olmalı, internet gerekmemeli
2. **Performans:** Gerçek zamanlı çalışmalı (latency <3 saniye)
3. **Türkçe:** Tüm arayüz ve yanıtlar Türkçe
4. **Erişilebilirlik:** Büyük butonlar, yüksek kontrast, klavye kısayolları
5. **Hata Toleransı:** Bir modül çalışmazsa diğerleri çalışmaya devam etmeli

## BONUS ÖZELLİKLER (Opsiyonel)

1. **Konuşma Geçmişi:** Önceki sorular/cevaplar listesi
2. **Favori Komutlar:** Hızlı erişim butonları
3. **Ses Kaydı:** Oturumları kaydet (.wav)
4. **İstatistikler:** Kullanım metrikleri (kaç soru, ortalama süre)
5. **Dark/Light Tema:** Tema değiştirme

## TEST SENARYOLARI

Uygulamayı şu senaryolarla test et:

**1. Canlı Asistan - Temel Test:**
```
1. "Canlı Asistan" butonuna tıkla
2. Kamerayı masaya çevir
3. Space'e bas, konuş: "Önümde ne var?"
4. AI cevabını dinle
5. Kamerayı hareket ettir (kapıyı göster)
6. Space'e bas, konuş: "Şimdi ne görüyorsun?"
7. AI yeni cevabı versin
✅ Beklenen: AI her seferinde güncel görüntüye göre cevap verir
```

**2. Sürekli Dialog Test:**
```
1. Canlı Asistan açık
2. Elini göster
3. "Kaç parmak?" → AI: "3 parmak"
4. Parmak sayısını değiştir
5. "Şimdi kaç?" → AI: "5 parmak"
6. El hareketi yap
7. "Ne yapıyorum?" → AI açıklar
✅ Beklenen: 5-6 soru-cevap sorunsuz devam etsin
```

**3. Nesne Tanıma Test:**
```
1. Farklı nesneler göster:
   - Telefon: "Bu ne?"
   - Kitap: "Elmdeki ne?"
   - Kalem: "Şimdi ne tutuyorum?"
   - Bardak: "Bu nesne ne?"
✅ Beklenen: Her nesneyi doğru tanısın
```

**4. Mesafe/Konum Test:**
```
1. Kamerayı bir nesneye çevir
2. "Ne kadar uzakta?" → AI tahmin etsin
3. Kamerayı yakınlaştır
4. "Şimdi ne kadar uzakta?" → AI güncelle
✅ Beklenen: Görece mesafe değişimini fark etsin
```

**5. Freeze Mode Test:**
```
1. Canlı Asistan açık
2. İlginç bir sahne
3. "Freeze" butonuna bas
4. Frame dondu
5. "Bu sahnede neler var?" → AI analiz etsin
6. Tekrar "Canlı Asistan" → stream devam
✅ Beklenen: Donmuş frame'e göre cevap, sonra canlı devam
```

**6. Multi-Turn Dialog:**
```
Dialog örneği:
👤: "Önümde ne var?"
🤖: "Bir masa görüyorum."
👤: "Üzerinde ne var?"
🤖: "Laptop ve bir fincan."
👤: "Fincan ne renk?"
🤖: "Beyaz fincan."
👤: "Laptop'un markası?"
🤖: "Detayı göremiyorum ama MacBook'a benziyor."
✅ Beklenen: Context korunur, takip soruları anlaşılır
```

**7. Hız Testi:**
```
1. 10 farklı soru sor
2. Her birinin süresini ölç:
   - Konuşma (1-2s)
   - STT (0.5s)
   - LLM (2-3s)
   - TTS (1-2s)
   - TOPLAM: <8 saniye
✅ Beklenen: Ortalama yanıt süresi 5-8 saniye
```

**8. Hata Durumları:**
```
- Kamera kapalıyken "Konuş" → Uyarı göster
- Mikrofon yokken konuş → Hata mesajı
- Ollama kapalıyken başlat → Net hata
- Çok gürültülü ortam → STT zorlanır ama çalışır
- Çok karanlık → "Görüntü çok karanlık" uyarısı
✅ Beklenen: Tüm hatalar yakalanır, uygulama crash olmaz
```

**9. Uzun Oturum Testi:**
```
1. 30 dakika boyunca canlı asistan açık
2. 20+ soru-cevap yap
3. Memory leak yok mu kontrol et
4. FPS düşmüyor mu kontrol et
5. CPU/RAM kullanımı stabil mi
✅ Beklenen: Performans stabil kalır
```

**10. Gerçek Kullanım Simülasyonu:**
```
Senaryo: Görme engelli kullanıcı evde
1. "Mutfakta mıyım?" → AI: "Evet, mutfak..."
2. "Ocak nerede?" → AI: "Sağınızda..."
3. "Tencere var mı?" → AI: "Evet, ocakta..."
4. "İçinde ne var?" → AI analiz eder
5. "Buzdolabı nerede?" → AI yönlendirir
✅ Beklenen: Pratik, yardımcı, doğal konuşma
```

## BAŞARI KRİTERLERİ

✅ Uygulama sorunsuz açılıyor
✅ **Canlı kamera stream çalışıyor (0.3-1 FPS)**
✅ **Video gerçek zamanlı ekranda görünüyor**
✅ Mikrofon çalışıyor (Space tuşu ile aktif)
✅ Vosk Türkçe gerçek zamanlı tanıyor (>%80 doğruluk)
✅ **Gemma 2B görüntü + metin birlikte işliyor**
✅ **AI her soruda güncel frame'e bakıyor**
✅ **Sürekli dialog mümkün (5+ soru-cevap)**
✅ **Konuşma geçmişi/context korunuyor**
✅ Piper Türkçe doğal sesle okuyor
✅ **End-to-end latency <8 saniye**
✅ **Frame capture latency <2 saniye**
✅ Offline çalışıyor (internet kesilse bile)
✅ GUI responsive (video stream sırasında donma yok)
✅ Threading doğru (UI thread bloke olmuyor)
✅ **Uzun süreli kullanım (30+ dakika) stabil**
✅ **Memory leak yok**
✅ Hatalar kullanıcı dostu şekilde gösteriliyor
✅ **Freeze mode çalışıyor**
✅ **FPS ayarlanabilir (0.3-2 FPS)**
✅ **Klavye kısayolları çalışıyor (Space, Esc, vb.)**

## ÇOK ÖNEMLİ - PROJE KALBI

**⭐ Projenin en önemli özelliği CANLI VİDEO ASİSTAN'dır:**

1. **Sürekli Stream:** Kamera açıkken sürekli görüntü alınmalı
2. **Gerçek Zamanlı:** Kullanıcı istediği an soru sorabilmeli
3. **Context-Aware:** Her cevap o anki görüntüye bakmalı
4. **Dialog Devam:** Konuşma geçmişi korunmalı
5. **Düşük Latency:** Frame capture <2s, total response <8s

**Threading Yapısı:**
```
Main Thread (GUI)
    ├─> Camera Thread (sürekli capture, 0.5 FPS)
    ├─> Audio Thread (mikrofon, on-demand)
    ├─> LLM Thread (Gemma işleme, asenkron)
    └─> TTS Thread (ses çıkışı, asenkron)
```

**Kritik Noktalar:**
- ❗ UI thread'i ASLA bloke etme
- ❗ Frame buffer kullan (en son 5-10 frame)
- ❗ Gemma'ya her soruda güncel frame gönder
- ❗ Context'i koru ama 20 mesajdan fazlasını tutma (memory)
- ❗ FPS çok yüksek olmasın (CPU tüketir), 0.5-1 FPS ideal
- ❗ Video stream GUI'de göster (kullanıcı neyin görüldüğünü görmeli)

Bu özellikler OLMADAN proje eksik kalır!
```

---

## 🎯 KULLANIM ÖRNEĞİ

Bu promptu şu AI araçlarına verebilirsiniz:

### 1. Claude (Anthropic)
```
Yukarıdaki promptu direkt olarak Claude'a yapıştır.
Claude tüm dosyaları oluşturacak ve açıklayacak.
```

### 2. ChatGPT (OpenAI)
```
Promptu GPT-4 veya GPT-4 Turbo'ya ver.
Adım adım dosyaları oluşturmasını iste.
```

### 3. Cursor AI
```
Yeni bir Python projesi aç.
Composer'a promptu yapıştır.
Tüm dosyaların otomatik oluşturulmasını iste.
```

### 4. GitHub Copilot
```
VS Code'da yeni bir klasör aç.
Copilot Chat'e promptu yapıştır.
Dosyaları tek tek oluşturmasını iste.
```

---

## 📝 PROMPT KULLANIM İPUÇLARI

### Adım Adım Yaklaşım

Eğer AI bir seferde çok fazla kod üretiyorsa veya hata yapıyorsa:

**1. Modüler İstek:**
```
"Önce sadece main.py dosyasını oluştur"
"Şimdi modules/stt.py dosyasını yaz"
"modules/llm.py dosyası için kodu ver"
```

**2. Test ve Debug:**
```
"main.py çalışmıyor, şu hatayı veriyor: [hata]
Nasıl düzeltirim?"
```

**3. Özellik Ekleme:**
```
"Konuşma geçmişi özelliği ekle"
"Tema değiştirme butonu ekle"
```

---

## 🔧 MANUEL KURULUM (AI Kullanmadan)

Eğer kendin kod yazmak istersen:

### 1. Proje Yapısını Oluştur
```bash
mkdir akilli-gozluk-demo
cd akilli-gozluk-demo
mkdir modules ui models assets logs
touch main.py requirements.txt README.md
```

### 2. Virtual Environment
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# venv\Scripts\activate  # Windows
```

### 3. Bağımlılıkları Kur
```bash
pip install -r requirements.txt
```

### 4. Modelleri İndir
```bash
# Ollama
ollama pull gemma:2b

# Vosk
cd models
wget https://alphacephei.com/vosk/models/vosk-model-small-tr-0.3.zip
unzip vosk-model-small-tr-0.3.zip
```

### 5. Test Et
```bash
python main.py
```

---

## 🎨 GÖRSEL REFERANSLAR

İdeal UI tasarımı için:

```
┌──────────────────────────────────────────────┐
│ 🎙️ AKILLI GÖZLÜK DEMO                      │
├──────────────────────────────────────────────┤
│                                              │
│  ╔════════════════════════════════════════╗ │
│  ║                                        ║ │
│  ║      📹 KAMERA ÖNİZLEME               ║ │
│  ║         [Canlı görüntü]               ║ │
│  ║                                        ║ │
│  ╚════════════════════════════════════════╝ │
│                                              │
│  ┌─────────────────────────────────────┐   │
│  │ 🎤 SEN: "Önümde ne var?"            │   │
│  │ 🤖 ASİSTAN: "Önünüzde bir masa var, │   │
│  │    yaklaşık 2 metre uzaklıkta."     │   │
│  └─────────────────────────────────────┘   │
│                                              │
│  [🎤 KONUŞ] [⏹️ DUR] [📷 FOTOĞRAF]        │
│  [🔄 SIFIRLA] [⚙️ AYARLAR]                │
│                                              │
│  Durum: 🟢 Hazır | ⏱️ 2.3s                │
└──────────────────────────────────────────────┘
```

---

## ✅ SONUÇ

Bu prompt ile:

1. ✅ **Tam çalışan demo** elde edersiniz
2. ✅ **Offline çalışır** (internet gerekmez)
3. ✅ **Türkçe** tam destek
4. ✅ **Modüler yapı** (kolay geliştirme)
5. ✅ **GUI** (kullanıcı dostu)
6. ✅ **Multimodal** (ses + görüntü)

Promptu kopyalayın ve AI'ya verin! 🚀
