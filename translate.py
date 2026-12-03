from openai import OpenAI

# ⚠️ 把下面引号里的内容替换成你刚才复制的 API Key
API_KEY = "sk-你的真实API密钥填在这里" 

# 初始化客户端，连接 DeepSeek
client = OpenAI(api_key=API_KEY, base_url="https://api.deepseek.com")

print("正在读取 input.txt 里的内容...")
# 读取英文文件
with open("input.txt", "r", encoding="utf-8") as f:
    english_text = f.read()

print("正在呼叫 AI 进行翻译...")
# 发送给 AI
response = client.chat.completions.create(
    model="deepseek-chat",
    messages=[
        {"role": "system", "content": "你是一个专业的翻译官，请把用户输入的英文精准翻译成中文，不要有多余的废话。"},
        {"role": "user", "content": english_text}
    ]
)

# 获取 AI 的回答
translated_text = response.choices[0].message.content

# 写入到新文件
with open("output.txt", "w", encoding="utf-8") as f:
    f.write(translated_text)

print("翻译成功！快去打开 output.txt 看看吧！")