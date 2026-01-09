from pydantic_ai.models.openai import OpenAIChatModel  # 关键修改
from pydantic_ai import Agent
from dotenv import load_dotenv
import os  # 新增，用于读取环境变量
import tools

load_dotenv()

# 初始化 DeepSeek 模型
model = OpenAIChatModel(
    model_name="MiniMax-M2.1"  # 注意：使用关键字参数 model_name
)


agent = Agent(model,
              system_prompt="You are an experienced programmer",
              tools=[tools.read_file, tools.list_files, tools.rename_file])

def main():
    history = []
    while True:
        user_input = input("Input: ")
        resp = agent.run_sync(user_input, message_history=history)
        history = list(resp.all_messages())
        print(resp.output)

if __name__ == "__main__":
    main()