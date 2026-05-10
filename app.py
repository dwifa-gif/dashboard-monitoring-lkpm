u = st.text_input("Username")
p = st.text_input("Password", type="password")

if st.button("Login"):
    if u in users and p == users[u]["password"]:
        st.session_state.login = True
        st.session_state.user = u
        st.session_state.role = users[u]["role"]
        st.rerun()
    else:
        st.error("Login gagal")