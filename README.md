# AI 求职面试助手 Agent

这是一个面向大学生求职场景的 AI Agent 项目。用户输入简历内容和岗位 JD，系统会自动分析简历与岗位的匹配度，并生成优化建议和面试题。

## 功能

- 分析简历中的技能和项目经历
- 分析岗位 JD 中的技能要求和职责描述
- 计算简历与岗位的技能匹配度
- 调用大模型生成中文求职分析报告
- 使用 Streamlit 提供网页交互界面

## 技术栈

- Python
- Streamlit
- OpenAI SDK
- DeepSeek API
- python-dotenv

## 项目结构

```text
resume_agent_learning/
├── app.py              # 网页入口
├── agent.py            # Agent 工作流
├── tools.py            # 简历/JD 分析工具
├── llm_client.py       # 大模型 API 调用
├── requirements.txt    # 项目依赖
├── .gitignore
└── README.md

## Agent 版本说明

本项目包含三种 Agent 实现方式：

1. 原生 Python Agent  
   直接调用普通 Python 函数完成简历分析、JD 分析和匹配度计算。

2. LangChain Tools Agent  
   使用 LangChain 的 `@tool` 将原生函数封装为 Tool，并通过 `.invoke()` 调用。

3. 自动选工具 Agent  
   使用 LangChain `create_agent` 创建自动工具调用 Agent，由大模型根据用户任务自动选择 `resume_match_tool` 完成分析。