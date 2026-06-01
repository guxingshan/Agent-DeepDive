from dotenv import load_dotenv
import os

# 强制覆盖已有环境变量，防止缓存干扰
load_dotenv(override=True) 

api_key = os.getenv("DASHSCOPE_API_KEY")
print(f"🔑 当前读取到的 Key: '{api_key[:8] if api_key else None}...'") # 👈 添加这行

if not api_key:
    raise ValueError("❌ DASHSCOPE_API_KEY 为空！请检查 .env 文件路径和变量名")

import os
import requests

class LLMWrapper:
    def __init__(self, model_name="deepseek-chat", api_key=None, base_url="https://dashscope.aliyuncs.com/compatible-mode/v1"):
        self.model_name = model_name
        # 如果初始化时没有传入 api_key，则尝试从环境变量 LLM_API_KEY 中读取
        self.api_key = api_key or os.getenv("LLM_API_KEY")
        self.base_url = base_url
        self.headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {self.api_key}"
        }

    def generate(self, prompt: str) -> str:
        # 适配 OpenAI 格式的 API (DeepSeek, Ollama, OpenAI 都通用)
        url = f"{self.base_url}/chat/completions"
        payload = {
            "model": self.model_name,
            "messages": [{"role": "user", "content": prompt}],
            "temperature": 0.0
        }
        
        try:
            response = requests.post(url, json=payload, headers=self.headers)
            response.raise_for_status()
            return response.json()['choices'][0]['message']['content']
        except Exception as e:
            return f"LLM Error: {str(e)}"