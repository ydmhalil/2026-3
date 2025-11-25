import ollama
from PIL import Image
import io

class LLMService:
    def __init__(self, model_name="gemma:2b"):
        self.model_name = model_name

    def generate_response(self, text_prompt, image_frame=None, history=None):
        """
        Gemma 2B ile cevap üret.
        image_frame: PIL Image veya numpy array (RGB)
        history: Konuşma geçmişi listesi
        """
        messages = []
        
        # System prompt
        system_prompt = "Sen görme engelli bir kullanıcıya yardım eden akıllı bir gözlük asistanısın. Kısa, net ve yardımsever cevaplar ver."
        messages.append({'role': 'system', 'content': system_prompt})

        # History ekle
        if history:
            for msg in history:
                messages.append({'role': 'user', 'content': msg['user']})
                messages.append({'role': 'assistant', 'content': msg['assistant']})

        # Mevcut mesajı oluştur
        user_message = {'role': 'user', 'content': text_prompt}
        
        # Eğer resim varsa ekle
        if image_frame is not None:
            # Numpy array ise PIL Image'a çevir
            if not isinstance(image_frame, Image.Image):
                image_frame = Image.fromarray(image_frame)
            
            # Byte'a çevir
            img_byte_arr = io.BytesIO()
            image_frame.save(img_byte_arr, format='JPEG')
            img_bytes = img_byte_arr.getvalue()
            
            user_message['images'] = [img_bytes]

        messages.append(user_message)

        try:
            response = ollama.chat(model=self.model_name, messages=messages)
            return response['message']['content']
        except Exception as e:
            print(f"LLM Hatası: {e}")
            return "Üzgünüm, şu anda cevap veremiyorum."
