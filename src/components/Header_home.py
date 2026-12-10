import streamlit as st

def header_home():
    logo_url = "https://img.icons8.com/?size=100&id=B6V5B8MGJVAh&format=png&color=000000"
    st.markdown(f"""
      <div style="display: flex; align-items: center; justify-content: center; margin-top:80px;">
           <img src="{logo_url}" width="100px" height="100px" /><br><br>
           <h1 style="color: white; text-align: center;">AI Attendance <br> System</h1>
      </div>
               """
                ,unsafe_allow_html=True)