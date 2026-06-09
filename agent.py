from dataclasses import asdict

from tools import analyze_resume, analyze_job, calculate_match
from llm_client import LLMConfig, ask_llm
from llm_client import LLMConfig, load_llm_config, ask_llm

def run_resume_agent(resume_text: str, jd_text: str, config: LLMConfig) -> dict:
    resume = analyze_resume(resume_text)
    job = analyze_job(jd_text)
    match = calculate_match(resume, job)

    result = {
        "resume_analysis": asdict(resume),
        "job_analysis": asdict(job),
        "match_analysis": asdict(match),
    }

    prompt = build_report_prompt(result)
    report = ask_llm(prompt, config)

    return {
        "report": report,
        "analysis": result,
    }

def build_demo_report(result: dict) -> str:
    match = result["match_analysis"]

    matched_skills = "、".join(match["matched_skills"])
    missing_skills = "、".join(match["missing_skills"])

    report = f"""
## 简历匹配分析报告

匹配度：{match["score"]}%

已匹配技能：{matched_skills}

缺失技能：{missing_skills}

建议：
1. 把已匹配技能写得更明显。
2. 针对缺失技能补项目或学习记录。
3. 准备和岗位相关的面试题。
"""

    return report


def build_report_prompt(result: dict) -> str:
    match = result["match_analysis"]
    resume = result["resume_analysis"]
    job = result["job_analysis"]

    prompt = f"""
请你根据以下工具分析结果，生成一份简历匹配分析报告。

要求：
1. 用中文回答，语气要客观、鼓励、适合大学生求职场景。
2. 给出匹配度判断，但不要使用“无法胜任”“不推荐”“根本性不同”等过度否定表达。
3. 说明候选人的优势，尤其要结合电子信息工程、传感器、STM32、Python 背景。
4. 说明缺失技能，并给出具体补足建议。
5. 给出 5 个面试题，每个问题后面说明考察点。
6. 最后给出一段“下一步学习建议”。

简历分析结果：
{resume}

岗位分析结果：
{job}

匹配分析结果：
{match}
"""

    return prompt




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

    config = load_llm_config()

    result = run_resume_agent(sample_resume, sample_jd, config)

    print(result["report"])
    print("---------")
    print(result["analysis"])