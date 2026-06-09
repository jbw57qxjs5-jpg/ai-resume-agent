from dataclasses import dataclass
from os import getenv

from dotenv import load_dotenv
from openai import OpenAI

@dataclass
class LLMConfig:
    api_key: str
    base_url: str
    model:str

def load_llm_config() -> LLMConfig:
    load_dotenv()

    return LLMConfig(
        api_key=getenv("LLM_API_KEY", ""),
        base_url=getenv("LLM_BASE_URL", "https://api.deepseek.com"),
        model=getenv("LLM_MODEL", "deepseek-chat"),
    )

def ask_llm(prompt: str, config: LLMConfig) -> str:
    client = OpenAI(
        api_key=config.api_key,
        base_url=config.base_url,
    )

    response = client.chat.completions.create(
        model=config.model,
        messages=[
            {
                "role": "system",
                "content": "你是一位专业的求职简历分析助手，请用中文给出具体建议。",
            },
            {
                "role": "user",
                "content": prompt,
            },
        ],
        temperature=0.3,
    )

    return response.choices[0].message.content

if __name__ == "__main__":
    config = load_llm_config()

    result = ask_llm("请用一句话解释什么是 AI Agent。", config)

    print(result)