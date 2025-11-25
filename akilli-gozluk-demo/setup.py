import os
import sys
import subprocess
import urllib.request
import zipfile
import shutil

def install(package):
    subprocess.check_call([sys.executable, "-m", "pip", "install", package])

def install_requirements():
    print("Paketler yükleniyor...")
    try:
        install("requests")
        install("tqdm")  # Progress bar için
    except:
        pass

    with open("requirements.txt", "r") as f:
        packages = f.readlines()
    
    for package in packages:
        package = package.strip()
        if not package or package.startswith("#"):
            continue
        
        print(f"Yükleniyor: {package}")
        try:
            install(package)
        except Exception as e:
            print(f"HATA: {package} yüklenemedi.")
            if "pyaudio" in package.lower():
                print("PyAudio yükleme hatası yaygındır. Lütfen şu komutu deneyin:")
                print("pip install pipwin && pipwin install pyaudio")
            print(f"Hata detayı: {e}")

def download_file(url, dest_path):
    import requests
    from tqdm import tqdm
    
    response = requests.get(url, stream=True)
    total_size = int(response.headers.get('content-length', 0))
    
    with open(dest_path, 'wb') as file, tqdm(
        desc=dest_path,
        total=total_size,
        unit='iB',
        unit_scale=True,
        unit_divisor=1024,
    ) as bar:
        for data in response.iter_content(chunk_size=1024):
            size = file.write(data)
            bar.update(size)

def setup_vosk():
    if os.path.exists("models/vosk-model-small-tr-0.3"):
        print("Vosk modeli zaten mevcut.")
        return

    print("Vosk modeli indiriliyor...")
    if not os.path.exists("models"):
        os.makedirs("models")
    
    url = "https://alphacephei.com/vosk/models/vosk-model-small-tr-0.3.zip"
    zip_path = "models/vosk.zip"
    
    try:
        download_file(url, zip_path)
        print("Model açılıyor...")
        with zipfile.ZipFile(zip_path, 'r') as zip_ref:
            zip_ref.extractall("models")
        os.remove(zip_path)
        print("Vosk kurulumu tamamlandı.")
    except Exception as e:
        print(f"Vosk kurulum hatası: {e}")

def setup_piper():
    # Piper modelini indir
    # Not: Piper için onnx ve json dosyaları gerekli
    model_dir = "models/piper-tr"
    if os.path.exists(model_dir):
        print("Piper modeli zaten mevcut.")
        return

    print("Piper modeli indiriliyor...")
    if not os.path.exists(model_dir):
        os.makedirs(model_dir)
        
    base_url = "https://huggingface.co/rhasspy/piper-voices/resolve/v1.0.0/tr/tr_TR/dfki/medium"
    files = ["tr_TR-dfki-medium.onnx", "tr_TR-dfki-medium.onnx.json"]
    
    try:
        for file in files:
            url = f"{base_url}/{file}?download=true"
            dest = os.path.join(model_dir, file)
            print(f"İndiriliyor: {file}")
            download_file(url, dest)
        print("Piper kurulumu tamamlandı.")
    except Exception as e:
        print(f"Piper kurulum hatası: {e}")

def check_ollama():
    try:
        subprocess.run(["ollama", "--version"], check=True, capture_output=True)
        print("Ollama yüklü.")
        print("Gemma 2B modeli kontrol ediliyor...")
        subprocess.run(["ollama", "pull", "gemma:2b"])
    except FileNotFoundError:
        print("UYARI: Ollama bulunamadı! Lütfen https://ollama.com adresinden indirin.")
    except Exception as e:
        print(f"Ollama hatası: {e}")

if __name__ == "__main__":
    print("=== AKILLI GÖZLÜK DEMO KURULUMU ===")
    install_requirements()
    setup_vosk()
    setup_piper()
    check_ollama()
    print("\nKurulum tamamlandı! 'python main.py' ile başlatabilirsiniz.")
