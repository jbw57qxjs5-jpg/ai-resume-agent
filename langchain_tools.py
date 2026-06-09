from dataclasses import asdict
import json

from langchain.tools import tool

from tools import (
    ResumeAnalysis,
    JobAnalysis,
    analyze_resume,
    analyze_job,
    calculate_match,
)

@tool(description="分析简历文本，提取技能、项目经历和文本长度，返回 JSON 字符串。")
def analyze_resume_tool(resume_text: str) -> str:
    result = analyze_resume(resume_text)
    return json.dumps(asdict(result), ensure_ascii=False)

@tool(description="分析岗位 JD 文本，提取岗位要求技能、职责要点和文本长度，返回 JSON 字符串。")
def analyze_job_tool(jd_text: str) -> str:
    result = analyze_job(jd_text)
    return json.dumps(asdict(result), ensure_ascii=False)

@tool(description="根据简历分析结果和岗位分析结果计算匹配度，返回 JSON 字符串。")
def calculate_match_tool(resume_analysis_json: str, job_analysis_json: str) -> str:
    resume_data = json.loads(resume_analysis_json)
    job_data = json.loads(job_analysis_json)

    resume = ResumeAnalysis(**resume_data)
    job = JobAnalysis(**job_data)

    result = calculate_match(resume, job)

    return json.dumps(asdict(result), ensure_ascii=False)

@tool(description="根据简历文本和岗位 JD 进行完整匹配分析，返回 JSON 字符串。")
def resume_match_tool(resume_text: str, jd_text: str) -> str:
    resume = analyze_resume(resume_text)
    job = analyze_job(jd_text)
    match = calculate_match(resume, job)

    result = {
        "resume_analysis": asdict(resume),
        "job_analysis": asdict(job),
        "match_analysis": asdict(match),
    }

    return json.dumps(result, ensure_ascii=False)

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

    resume_result = analyze_resume_tool.invoke({
        "resume_text": sample_resume
    })

    job_result = analyze_job_tool.invoke({
        "jd_text": sample_jd
    })

    match_result = calculate_match_tool.invoke({
        "resume_analysis_json": resume_result,
        "job_analysis_json": job_result,
    })

    match_full_result = resume_match_tool.invoke({
        "resume_text": sample_resume,
        "jd_text": sample_jd,
    })

    print(match_full_result)

