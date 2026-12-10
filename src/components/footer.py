import streamlit as st

def footer():
    st.markdown("""
         <footer class="footer">
            <p>© 2026 AI Attendance System by Abhishek.</p>
            </footer>
                <style>
            .footer {   
            position: fixed;
            left: 0;
            bottom: 0;
            width: 100%;
            background-color: black;
            color: white;
            text-align: center;
            """
                ,unsafe_allow_html=True)