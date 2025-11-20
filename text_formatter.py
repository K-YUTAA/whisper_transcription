import requests
import json

class TextFormatter:
    def __init__(self, model="gemma2:9b-instruct-q4_K_M"):
        self.model = model
        self.url = "http://localhost:11434/api/generate"
    
    def format_text(self, raw_text):
        if not raw_text:
            return ""
            
        print(f"Formatting text with {self.model}...")
        
        prompt = f"""あなたは優秀な編集者です。以下の音声認識テキストを、文脈に合わせて自然な日本語に修正してください。
特に、**音が似ているが意味が通らない誤変換（例：「モジョウコシ」→「文字起こし」）を、文脈から推測して積極的に正しい単語に直してください。**
句読点も適切に追加してください。

**重要：修正後のテキストのみを出力してください。説明や「変更点」などの付加情報は一切不要です。**

元のテキスト：
{raw_text}

修正後のテキスト："""
        
        payload = {
            "model": self.model,
            "prompt": prompt,
            "stream": False
        }
        
        try:
            response = requests.post(self.url, json=payload)
            response.raise_for_status()
            result = response.json()
            formatted = result['response'].strip()
            print(f"Formatted: {formatted}")
            return formatted
        except requests.exceptions.ConnectionError:
            print("Error: Could not connect to Ollama. Is it running? (ollama serve)")
            return raw_text # Fallback to raw text
        except Exception as e:
            print(f"Formatting error: {e}")
            return raw_text
