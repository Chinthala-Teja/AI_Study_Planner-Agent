"""Test script to verify OpenRouter API setup"""
import os
import requests
from dotenv import load_dotenv

load_dotenv()

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")

if not OPENROUTER_API_KEY:
    print("❌ ERROR: OPENROUTER_API_KEY not found in .env file")
    print("📋 Action: Add your API key to .env")
    print("🔗 Get free key: https://openrouter.ai/")
    exit(1)

print(f"✓ API Key found: {OPENROUTER_API_KEY[:20]}...")

# Test different free models
models_to_test = [
    "grok-2-1212",
    "meta-llama/llama-3-8b-instruct",
    "openai/gpt-3.5-turbo",
    "mistralai/mistral-7b-instruct",
]

OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"

for model in models_to_test:
    print(f"\n🧪 Testing model: {model}")
    
    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json",
    }
    
    payload = {
        "model": model,
        "messages": [
            {"role": "user", "content": "Say 'Hello' only."}
        ],
        "temperature": 0.7,
        "max_tokens": 100,
    }
    
    try:
        response = requests.post(OPENROUTER_URL, headers=headers, json=payload, timeout=10)
        
        if response.status_code == 200:
            print(f"  ✅ {model} - WORKS! ✓")
        elif response.status_code == 404:
            print(f"  ❌ {model} - NOT AVAILABLE (404)")
        elif response.status_code == 401:
            print(f"  ❌ {model} - AUTH FAILED (401) - Check your API key")
        else:
            print(f"  ⚠️  {model} - Status: {response.status_code}")
            
    except Exception as e:
        print(f"  ⚠️  {model} - Error: {str(e)}")

print("\n" + "="*50)
print("📝 NEXT STEPS:")
print("1. Note which model(s) worked above")
print("2. Update the MODEL variable in ai_agent.py")
print("3. Restart the application")
print("="*50)
