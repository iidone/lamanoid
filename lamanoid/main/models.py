from django.db import models
import requests
import json
import re
import time
import logging

logger = logging.getLogger(__name__)

def truncate_complete_sentences(text: str, max_length: int = 1000) -> str:
    if len(text) <= max_length:
        return text
    
    truncated = text[:max_length]

    match = re.search(r'[.!?]\s+[А-ЯA-Z]', truncated[::-1])
    if match:
        end_pos = max_length - match.start()
        return truncated[:end_pos]

    last_space = truncated.rfind(' ')
    if last_space > 0:
        return truncated[:last_space]
    
    return truncated

class LlamaModel:
    def generate_response(self, prompt: str) -> str:
        url = "http://localhost:11434/api/generate"
        payload = {
            "model": "llama3:8b-instruct-q4_0",
            "prompt": prompt,
            "stream": False,
            "options": {
                "temperature": 0.7,
                "top_p": 0.9,
                "num_predict": 2000
            }
        }
        
        logger.info(f"Sending request to Ollama: {prompt[:50]}...")
        start_time = time.time()
        
        try:
            response = requests.post(url, json=payload, timeout=120)
            response.raise_for_status()
            
            end_time = time.time()
            logger.info(f"Ollama response time: {end_time - start_time:.2f}s")
            
            result = response.json()
            response_text = truncate_complete_sentences(result["response"])
            
            logger.info(f"Ollama response: {response_text[:100]}...")
            return response_text
            
        except requests.exceptions.Timeout:
            logger.error("Ollama request timeout")
            return "Извините, запрос занял слишком много времени. Попробуйте еще раз."
        except requests.exceptions.ConnectionError:
            logger.error("Cannot connect to Ollama")
            return "Ошибка: Не удается подключиться к Ollama. Убедитесь, что Ollama запущен."
        except Exception as e:
            logger.error(f"Ollama error: {e}")
            return f"Извините, произошла ошибка: {str(e)}"