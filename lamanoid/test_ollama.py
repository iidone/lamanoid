import requests
import json
import time

def test_ollama():
    print("Testing Ollama connection...")

    try:
        health_response = requests.get("http://localhost:11434/", timeout=5)
        print(f"Ollama health check: {health_response.status_code}")
    except Exception as e:
        print(f"Ollama server not available: {e}")
        return False

    try:
        models_response = requests.get("http://localhost:11434/api/tags", timeout=5)
        print(f"Available models: {models_response.json()}")
    except Exception as e:
        print(f"Error getting models: {e}")

    try:
        url = "http://localhost:11434/api/generate"
        payload = {
            "model": "llama3",
            "prompt": "Hello",
            "stream": False
        }
        
        start_time = time.time()
        response = requests.post(url, json=payload, timeout=30)
        end_time = time.time()
        
        print(f"Response time: {end_time - start_time:.2f} seconds")
        print(f"Status code: {response.status_code}")
        
        if response.status_code == 200:
            result = response.json()
            print(f"Success! Response: {result['response']}")
            return True
        else:
            print(f"Error: {response.text}")
            return False
            
    except Exception as e:
        print(f"Error testing Ollama: {e}")
        return False

if __name__ == "__main__":
    test_ollama()