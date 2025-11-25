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
