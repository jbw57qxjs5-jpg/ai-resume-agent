import streamlit as st

from agent import run_resume_agent
from langchain_agent import run_langchain_agent
from auto_agent import run_auto_agent
from llm_client import load_llm_config


st.set_page_config(page_title="AI 求职面试助手 Agent")
agent_version = st.radio(
    "请选择 Agent 版本",
    ["原生 Python Agent", "LangChain Tools Agent", "自动选工具 Agent"],
)

st.title("AI 求职面试助手 Agent")
st.write("这是我的第一个 AI Agent 简历项目。")

resume_text = st.text_area(
    "请输入你的简历内容",
    value="""我是电子信息工程专业学生。
会 Python、Git、STM32 和传感器数据分析。
做过一个环境监测系统项目。""",
    height=200,
)

jd_text = st.text_area(
    "请输入岗位 JD",
    value="""AI 应用开发实习生
要求熟悉 Python、RAG、LangChain。
负责 AI Agent 项目开发和数据分析。
有嵌入式或传感器经验优先。""",
    height=200,
)

if st.button("开始分析"):

    if not resume_text.strip() or not jd_text.strip():
        st.warning("请先输入简历和岗位 JD。")
    else:
        config = load_llm_config()

        try:
            with st.spinner("Agent 正在分析中..."):
                if agent_version == "自动选工具 Agent":
                    result = run_auto_agent(resume_text, jd_text)
                elif agent_version == "LangChain Tools Agent":
                    result = run_langchain_agent(resume_text, jd_text, config)
                else:
                    result = run_resume_agent(resume_text, jd_text, config)


            st.subheader("分析报告")
            st.info(f"当前使用：{agent_version}")
            st.markdown(result["report"])

            with st.expander("查看中间过程"):
                if "analysis" in result:
                    st.json(result["analysis"])
                else:
                    st.write(result["messages"])

        except Exception as e:
            st.error("分析失败，请检查 API Key、网络连接或模型配置。")
            st.exception(e)