import json

from langchain_tools import (
    analyze_resume_tool,
    analyze_job_tool,
    calculate_match_tool,
)

from agent import build_report_prompt
from llm_client import load_llm_config, ask_llm

def run_langchain_agent(resume_text: str, jd_text: str, config) -> dict:
    resume_result = analyze_resume_tool.invoke({
        "resume_text": resume_text
    })

    job_result = analyze_job_tool.invoke({
        "jd_text": jd_text
    })

    match_result = calculate_match_tool.invoke({
        "resume_analysis_json": resume_result,
        "job_analysis_json": job_result,
    })

    result = {
        "resume_analysis": json.loads(resume_result),
        "job_analysis": json.loads(job_result),
        "match_analysis": json.loads(match_result),
    }

    prompt = build_report_prompt(result)
    report = ask_llm(prompt, config)

    return {
        "report": report,
        "analysis": result,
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

    config = load_llm_config()

    result = run_langchain_agent(sample_resume, sample_jd, config)

    print(result["report"])
    print("---------")
    print(result["analysis"])