import streamlit as st

st.title("👤 ユーザー情報表示")

if 'user_name' in st.session_state and st.session_state.user_name:
    st.success("✅ 保存されている情報:")
    col1, col2 = st.columns(2)
    
    with col1:
        st.metric("名前", st.session_state.user_name) 
        st.metric("学年", st.session_state.grade)
        # 年齢(old)を表示 🎂
        st.metric("年齢", f"{st.session_state.old} 歳")
        
    with col2:
        if st.session_state.get('hobbies'): 
            st.write("**趣味:**") 
            for hobby in st.session_state.hobbies: 
                st.write(f"- {hobby}")
        else:
            st.write("**趣味:** 未設定")
            
    st.balloons()

else:
    st.error("⚠️ ユーザー情報が設定されていません")
    st.write("メインページで情報を入力してください 👈")