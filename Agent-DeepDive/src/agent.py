from src.llm import LLMWrapper
from src.tools import TOOLS, TOOL_DESCRIPTIONS
from src.prompts import SYSTEM_PROMPT


class SimpleReActAgent:
    """基于 ReAct 范式的简单智能体实现"""

    def __init__(self, llm: LLMWrapper):
        self.llm = llm
        self.tools = TOOLS
        self.history = []

    def run(self, query: str) -> str:
        """
        执行 ReAct 循环处理用户查询
        :param query: 用户输入的问题
        :return: 最终答案或错误信息
        """
        # 构建初始 Prompt
        tool_names = ", ".join(self.tools.keys())
        full_prompt = (
            SYSTEM_PROMPT.format(tool_names=tool_names)
            + f"\n\nTools Description:\n{TOOL_DESCRIPTIONS}\n\nQuestion: {query}"
        )

        print(f"\n🤖 Agent Start processing: '{query}'\n" + "-" * 30)

        for _ in range(5):  # 最多循环 5 次，防止死循环
            # 1. 调用 LLM
            response = self.llm.generate(full_prompt)
            print(f"🧠 Thought/Action:\n{response}\n")

            # 2. 解析输出 (简单的字符串匹配解析)
            if "Final Answer:" in response:
                return response.split("Final Answer:")[-1].strip()

            elif "Action:" in response and "Action Input:" in response:
                action_line = [line for line in response.split("\n") if "Action:" in line][0]
                action_input_line = [line for line in response.split("\n") if "Action Input:" in line][0]

                action = action_line.split("Action:")[-1].strip()
                action_input = action_input_line.split("Action Input:")[-1].strip()

                # 3. 执行工具
                if action in self.tools:
                    observation = self.tools[action](action_input)
                    print(f"🔧 Tool Used: {action} | Input: {action_input}")
                    print(f"👀 Observation: {observation}\n" + "-" * 30)

                    # 4. 将结果追加到 Prompt 历史中
                    full_prompt += f"\n{response}\nObservation: {observation}\nThought:"
                else:
                    return f"Error: Action '{action}' not found."
            else:
                return "Error: Could not parse LLM response."

        return "Error: Max iterations reached."