import json

# 读取你的文件内容
with open("chat_history/user_003", "r", encoding="utf-8") as f:
    # JSON.loads 会自动把 \u 转换成中文，并把字符串变成 Python 列表
    chat_data = json.load(f)

# 遍历每一条记录
for item in chat_data:
    # item['data']['content'] 就是你要的纯文本
    print(f"【{item['type']}】: {item['data']['content']}")
    print("-" * 50) # 打印分隔线