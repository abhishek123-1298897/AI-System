import streamlit as st
from src.screen.Home_screen import home_screen
from src.screen.Student_screen import student_screen
from src.screen.Teacher_screen import teacher_screen,teacher_screen_login,teacher_screen_register

def main():

    if 'login_state' not in st.session_state:
        st.session_state['login_state'] = None
    match st.session_state['login_state']:
       case 'Teacher':
          teacher_screen() 
       case "Student":
          student_screen()
       case None:
            home_screen()

main()                