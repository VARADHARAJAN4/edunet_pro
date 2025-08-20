import streamlit as st
import sqlite3
from streamlit_option_menu import option_menu
import google.generativeai as genai

def home():
    st.title("Home")
    st.write("Welcome to the Home page!")

def sign_in():
    st.title("Sign IN")
    st.write("Please enter your credentials to sign in.")
    username=st.text_input("Username")
    password=st.text_input("Password", type="password")
    if st.button("Sign In"):
        try:
            conn = sqlite3.connect('users.db')
            c = conn.cursor()
            c.execute('''CREATE TABLE IF NOT EXISTS users
                        (username TEXT, email TEXT, password TEXT)''')
            c.execute("SELECT * FROM users WHERE username=? AND password=?", (username, password))
            user = c.fetchone()
            conn.close()
            if user:
                st.success("😶‍🌫️Signed in successfully!")
                # st.fetchall(user)
            else:
                st.error("Invalid credentials. Please try again.")
        except Exception as e:
            st.error(f"Error signing in: {e}")

def sign_up():
    st.title("Sign UP")
    st.write("Create a new account.")
    username=st.text_input("Username")
    email=st.text_input("Email")
    password=st.text_input("Password", type="password")
    if st.button("Sign Up"):
        try:
            conn= sqlite3.connect('users.db')
            c = conn.cursor()   
            c.execute('''CREATE TABLE IF NOT EXISTS users
                    (username TEXT, email TEXT, password TEXT)''')
            c.execute("INSERT INTO users (username, email, password) VALUES (?, ?, ?)", (username, email, password)).fetchone()
            conn.commit()
            conn.close()
            st.success("Account created successfully!")
        except Exception as e:
            st.error(f"Error creating account: {e}")

def contact_us():
    st.title("Contact Us")
    st.write("Get in touch with us.")
    st.text_input("Your Name")
    st.text_input("Your Email") 
    st.text_area("Your Message")
    st.button("Send Message")

with st.sidebar:
    selected = option_menu("Main Menu", ["Home", 'Sign IN','Sign UP','Contact Us','Gemini chat'], 
        icons=['house', 'box-arrow-in-right','person-add','envelope'], menu_icon="cast", default_index=0)
if selected == 'Home':
    home()
elif selected == 'Sign IN':
    sign_in()
elif selected == 'Sign UP':
    sign_up()
elif selected == 'Contact Us':
    contact_us()
elif selected == 'Gemini chat': # ===>>> Call gemini api integration
    st.title("Chat with Gemini")
    prompt = st.text_input("Asked me Any Thing")
    if prompt and st.button("Send"):
        # API Configuration
        genai.configure(api_key="AIzaSyCWzcmk2_yHv7v9Bg9Q-iQlU-mHEeiTnBU")
        # Model Initialization
        model = genai.GenerativeModel("models/gemini-1.5-flash-latest")
        # Generate Response
        response = model.generate_content(prompt)
        # Display Response
        st.write(response.text)