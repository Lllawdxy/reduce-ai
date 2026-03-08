import streamlit as st
from humanizer_agent import TextHumanizerAgent

# ================= 页面设置 =================
st.set_page_config(page_title="纯手工降 AI 味工具", page_icon="✍️", layout="wide")

st.title("✂️ 文本 '去 AI 味' 洗稿机")
st.markdown("把你在 ChatGPT/文心一言/Kimi 那里生成的干瘪文案贴在下面，我会用**【先挑刺，后重塑】**的专家逻辑，把它变成有血有肉的真人表达。")

# ================= 安全读取 API 密钥 =================
try:
    API_KEY = st.secrets["DEEPSEEK_API_KEY"]
except KeyError:
    st.error("🚨 致命错误：未找到 API 密钥配置。")
    st.stop()

# ================= 用户输入区 =================
user_input = st.text_area("🤖 请粘贴需要处理的 AI 文本：", height=200, 
                          placeholder="例如：在这个快节奏的现代社会中，健身不仅能促进我们身体机能的提升，更能有效缓解工作带来的心理压力。综上所述，制定一个合理的运动计划至关重要...")

# ================= 核心执行逻辑 =================
if st.button("✨ 一键注入灵魂", type="primary"):
    if not user_input:
        st.warning("⚠️ 框里空空的，先贴一段文字吧！")
    else:
        agent = TextHumanizerAgent(api_key=API_KEY)
        
        with st.spinner("AI 正在自我反省并拼命重写中..."):
            # 调用我们新写的 run_humanization 方法，同时获取两个结果
            critique, final_text = agent.run_humanization(user_input)
            
            st.divider() # 画一条华丽的分割线
            
            # 使用 Streamlit 的分栏功能，左边放原版和诊断，右边放结果
            col1, col2 = st.columns(2)
            
            with col1:
                st.subheader("🧐 诊断报告")
                st.info(critique)
                
            with col2:
                st.subheader("💡 注入灵魂后的成稿")
                st.success(final_text)