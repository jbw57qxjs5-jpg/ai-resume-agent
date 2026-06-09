from langchain.agents import create_agent
from langchain_openai import ChatOpenAI

from langchain_tools import resume_match_tool
from llm_client import load_llm_config

def create_resume_auto_agent():
    config = load_llm_config()

    model = ChatOpenAI(
        api_key=config.api_key,
        base_url=config.base_url,
        model=config.model,
        temperature=0.3,
    )

    tools = [resume_match_tool]

    agent = create_agent(
        model=model,
        tools=tools,
        system_prompt="""
你是一位适合大学生求职场景的 AI 简历分析助手。
当用户提供简历和岗位 JD 时，你应该调用 resume_match_tool 进行分析。
回答要中文、客观、鼓励，并给出具体修改建议和面试题。
""",
    )

    return agent


def run_auto_agent(resume_text: str, jd_text: str) -> dict:
    agent = create_resume_auto_agent()

    user_input = f"""
请分析下面这份简历和岗位 JD 的匹配情况，并给出优化建议。

简历：
{resume_text}

岗位 JD：
{jd_text}
"""

    result = agent.invoke({
        "messages": [
            {
                "role": "user",
                "content": user_input,
            }
        ]
    })

    final_message = result["messages"][-1]

    return {
        "report": final_message.content,
        "messages": result["messages"],
    }

if __name__ == "__main__":
    sample_resume = """
    我是电子信息工程专业学生。
    会 Python、Git、STM32 和传感器数据分析。
    做过一个环境监测系统项目。
    """

    sample_jd = """
    AI 应用开发实习生
    要求熟悉 Python、RAG、LangChain。
    负责 AI Agent 项目开发和数据分析。
    有嵌入式或传感器经验优先。
    """

    result = run_auto_agent(sample_resume, sample_jd)

    print(result["report"])
