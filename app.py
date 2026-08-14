import streamlit as st

st.title("🎉 我的第一个手机应用")
st.write("你好！这是我用 Streamlit 部署的第一个网页应用。")

name = st.text_input("请输入你的名字：")

if name:
    st.success(f"欢迎你，{name}！系统运行正常！")
