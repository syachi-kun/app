import streamlit as st

st.title("📝 ユーザー情報入力")

# session stateの初期化
if 'user_name' not in st.session_state:
    st.session_state.user_name = ""
if 'grade' not in st.session_state:
    st.session_state.grade = ""
if 'hobbies' not in st.session_state:
    st.session_state.hobbies = []
if 'old' not in st.session_state:
    st.session_state.old = 0  # 年齢なので初期値は数値(0など)にしておきます

# 入力フィールド
name = st.text_input("名前")
grade = st.selectbox("学年", ["", "小学5年", "小学6年", "中学1年", "中学2年", "中学3年"])
hobbies = st.multiselect("趣味", ["読書📖", "スポーツ⚽", "ゲーム🎮", "音楽♪", "絵画🎨", "その他❓"])
old = st.slider("年齢", 0, 100)

# 入力した値を保存
if st.button("情報を保存"):
    # session_stateに各値を保存 💾
    st.session_state.user_name = name
    st.session_state.grade = grade
    st.session_state.hobbies = hobbies
    st.session_state.old = old
    
    st.success("🎉 情報を保存しました!")