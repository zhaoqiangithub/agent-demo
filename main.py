#### main.py  用的库是 pydantic 模型是 gemini
## pydantic_ai 支持多种模型后端的框架
from pydantic_ai.models.gemini import GeminiModel
from pydantic_ai import Agent

from dotenv import load_dotenv
import tools

# apikey 放在 .env 文件中，通过python -dotenv 读取。跟环境变量类似，不要提交到代码
load_dotenv()
model = GeminiModel("gemini-2.5-flash-preview-04-17")

# 把工具传给 agent，模型、agent、工具函数已经全部准备好了
agent = Agent(model,
              system_prompt="You are an experienced programmer",
              tools=[tools.read_file, tools.list_files, tools.rename_file])

def main():
    history = []
    while True:
        user_input = input("Input: ")
        resp = agent.run_sync(user_input,
                              message_history=history) # 把用户输入通过run_sync传给agent
        history = list(resp.all_messages())
        print(resp.output)


if __name__ == "__main__":
    main()