import streamlit as st

def main():

    if 'login_state' not in st.session_state:
        st.session_state['login_state'] = None
    match st.session_state['login_state']:
       case 'Teacher':
          Teacher_screen() 
       case "Student":
          Student_screen()
       case None:
            Home_screen()

main()                