from dotenv import load_dotenv
from pathlib import Path
from openai import OpenAI
import os

# ================= 配置加载与诊断 =================
env_path = Path(__file__).parent / "API.env"
print(f"📂 期望的 .env 路径: {env_path}")
print(f"📄 文件是否存在: {env_path.exists()}")

# verbose=True 会在控制台打印实际读取到的变量名（不会打印值）
result = load_dotenv(dotenv_path=env_path, override=True, verbose=True)
print(f"✅ load_dotenv 返回值: {result}")

api_key = os.getenv("DASHSCOPE_API_KEY")
print(f"🔑 当前读取到的 Key: '{api_key[:8] if api_key else None}...'")

if not api_key:
    raise ValueError(
        "❌ DASHSCOPE_API_KEY 为空！\n"
        f"   请检查 {env_path} 是否存在，且内容格式为: DASHSCOPE_API_KEY=sk-xxx\n"
        "   注意：等号两边不能有空格，值不要加引号，变量名必须大写"
    )

# ================= LLM 客户端初始化 =================
client = OpenAI(
    api_key=api_key,
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
)

# ================= 测试调用 =================
if __name__ == "__main__":
    print("\n🚀 正在测试通义千问 API 连接...")
    try:
        response = client.chat.completions.create(
            model="qwen-plus",
            messages=[{"role": "user", "content": "你好，请用一句话介绍你自己"}],
        )
        print(f"✅ 调用成功！模型回复: {response.choices[0].message.content}")
    except Exception as e:
        print(f"❌ API 调用失败: {type(e).__name__}: {e}")