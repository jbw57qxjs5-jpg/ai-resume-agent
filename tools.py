from dataclasses import dataclass


@dataclass
class ResumeAnalysis:
    skills: list[str]
    project_lines: list[str]
    text_length: int

@dataclass
class JobAnalysis:
    required_skills: list[str]
    responsibilities: list[str]
    text_length: int

@dataclass
class MatchAnalysis:
    score: int
    matched_skills: list[str]
    missing_skills: list[str]

SKILL_KEYWORDS = [
    "python",
    "git",
    "linux",
    "pandas",
    "streamlit",
    "langchain",
    "rag",
    "openai",
    "deepseek",
    "stm32",
    "单片机",
    "嵌入式",
    "传感器",
]

def _find_skills(text: str) -> list[str]:
    lower_text = text.lower()
    found = []

    for skill in SKILL_KEYWORDS:
        if skill.lower() in lower_text:
            found.append(skill)

    return sorted(set(found))

def analyze_resume(resume_text: str) -> ResumeAnalysis:
    skills = _find_skills(resume_text)
    project_lines = _find_project_lines(resume_text)
    text_length = len(resume_text)

    return ResumeAnalysis(
        skills=skills,
        project_lines=project_lines,
        text_length=text_length,
    )

def _find_project_lines(text: str) -> list[str]:
    lines = text.splitlines()
    project_lines = []

    for line in lines:
        line = line.strip()

        if not line:
            continue

        if "项目" in line or "系统" in line or "开发" in line:
            project_lines.append(line)

    return project_lines

def analyze_job(jd_text: str) -> JobAnalysis:
    required_skills = _find_skills(jd_text)
    responsibilities = _find_responsibility_lines(jd_text)
    text_length = len(jd_text)

    return JobAnalysis(
        required_skills=required_skills,
        responsibilities=responsibilities,
        text_length=text_length,
    )

def _find_responsibility_lines(text: str) -> list[str]:
    lines = text.splitlines()
    responsibilities = []

    for line in lines:
        line = line.strip()

        if not line:
            continue

        if "负责" in line or "要求" in line or "熟悉" in line or "优先" in line:
            responsibilities.append(line)

    return responsibilities

def calculate_match(resume: ResumeAnalysis, job: JobAnalysis) -> MatchAnalysis:
    resume_skills = set(resume.skills)
    required_skills = set(job.required_skills)

    matched_skills = sorted(resume_skills & required_skills)
    missing_skills = sorted(required_skills - resume_skills)

    if len(required_skills) == 0:
        score = 50
    else:
        score = round(len(matched_skills) / len(required_skills) * 100)

    return MatchAnalysis(
        score=score,
        matched_skills=matched_skills,
        missing_skills=missing_skills,
    )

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

    resume_result = analyze_resume(sample_resume)
    job_result = analyze_job(sample_jd)
    match_result = calculate_match(resume_result, job_result)

    print(resume_result)
    print(job_result)
    print(match_result)