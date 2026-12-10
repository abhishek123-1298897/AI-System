import streamlit as st

from src.components.Header_home import header_home
from src.ui.style_base_layout import style_base_layout
from src.components.footer import footer

def home_screen():
    footer()
    header_home()
    style_base_layout()

    col1, col2 = st.columns(2)
    
    with col1:
            st.header("I'm a Teacher")
            if st.button("Teacher Portal",type="primary"):
                st.session_state['login_state'] = 'Teacher'
                st.rerun()
    with col2:
            st.header("I'm a Student"   )
            if st.button("Student Portal",type="secondary"):
                st.session_state['login_state'] = 'Student'
                st.rerun()