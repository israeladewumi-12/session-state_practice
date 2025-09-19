import streamlit as st
import pandas as pd
from datetime import date as dt
import matplotlib.pyplot as plt
import numpy as np

st.title('My Streamlit App')
st.write('Hello streamlit!')
st.subheader('This is a subheader')
st.header('This is a header')
st.text('This is a text element')
st.markdown("[Google](https://www.google.com)")
# markdown cheat sheet
list = ['1, 2, 3'
        , '4, 5, 6'
        , '7, 8, 9']
st.json(list)

code = """
print('Hello world' \
'\nThis is a code block' \
'def my_function():\n' \
'    print("Hello from my_function")')
"""
st.code(code, language='python')

table= pd.DataFrame({
                    "Column 1:": [1, 2, 3, 4, 5, 6, 7, 200, 9],
                   "Column 2": [10, 20, 30, 40, 50, 60, 70, 80, 90],
                   'Column 3': [100, 200, 300, 400, 500, 600, 700, 800, 900]})
st.table(table)
st.dataframe(table)
st.line_chart(table)
st.bar_chart(table)
st.image('C:\streamlit_practice\WhatsApp Image 2025-08-06 at 12.43.42_30a12ae9.jpg', caption='Python Streamlit Image', width= 300)
st.audio('C:\streamlit_practice\Kaestrings_-_Tare_Live_.mp3', format='audio/mp3,', start_time=2)
# things to work on
# app where data code can be viewed
# where dataset can be hidden with json
# app where visulosation can be a link
# data professor


# streamlit project ideas
# data visualisation app, that can analyse describe and show the info of a data just by uploading itthe system.
# it will include insights, if data has nan value it will tell you the necessary steps to take and wil tell you how many columns has nan values, it will also show the data in a table format, and it will also show the data in a graph format.

def change():
    print(st.session_state.checker)
state = st.checkbox("Check box", value=True, on_change=change, key='checker')
radio_btn = st.radio("In which country do you live?", options=['India', 'USA', 'UK'], horizontal=False, key='radio_btn')
print(radio_btn)
def btn_Click():
    print("Button clicked")
btn = st.button("Show code", on_click=btn_Click, key='btn')
if btn == True:
    st.code(code, language='python')
st.selectbox('select your country', options=['India', 'USA', 'UK'], index=0, key='selectbox')



# Initialize session state
if 'show_code' not in st.session_state:
    st.session_state.show_code = False

# Define function to toggle code display
def toggle_code():
    st.session_state.show_code = not st.session_state.show_code
    print("Button clicked")

# Button to toggle
st.button("Show/Hide code", on_click=toggle_code)

# Example code to show
code = '''
def greet(name):
    return f"Hello, {name}"
'''

# Conditionally show code
if st.session_state.show_code:
    st.code(code, language='python')

multiselect = st.multiselect('Select your favorite fruits', options=['Apple', 'Banana', 'Cherry', 'Date'], default=['Apple', 'Banana'], key='multiselect')
st.write("You selected:", multiselect)
# file = st.file_uploader("upload a file", type=['csv', 'excel'], key='file_uploader')

st.title("Upload and View Dataset")

# File uploader
file = st.file_uploader("Upload a file", type=['csv', 'xlsx'], key='file_uploader')


# Check if a file was uploaded
if file is not None:
    # Try to read CSV or Excel based on extension
    try:
        if file.name.endswith('.csv'):
            df = pd.read_csv(file)
        else:
            df = pd.read_excel(file)
        
        st.success("File uploaded successfully!")
        st.subheader("Dataset Preview")
        st.dataframe(df)  # Display the dataframe as a table
        st.line_chart(df)  # Display a line chart of the dataframe

    except Exception as e:

     
        st.error(f" Error reading file: {e}")
slide = st.slider('select a number', min_value=0, max_value=100, key='slider') 
date = st.date_input('select date', min_value=dt(1900,1,1),max_value=dt(2025,1,1),  key='date_input')

with st.form("my_form"):
    name = st.text_input("Enter your name", key='text_input')
    email = st.text_input("Enter your email", key='email_input')
    submit_button = st.form_submit_button(label="Submit")
    if submit_button:
        st.write(f"Name: {name}")
        st.write(f"Email: {email}")
# Displaying a progress bar
progress = st.progress(0)
for i in range(10):
    progress.progress(i + 1)
    st.text(f"Progress: {i + 1}%")

with st.sidebar:
    st.title("Sidebar Title")
    st.write("This is a sidebar")
    st.button("Click me", key='sidebar_button')
    st.selectbox('Select an option', options=['Option 1', 'Option 2', 'Option 3'], key='sidebar_selectbox')
    opt = st.sidebar.radio("select which radio", options=["Line Chart", "Scatter Plot", "Histogram"], key='sidebar_radio')
    if opt == 'Line Chart':
            x = np.linspace(0, 10, 100)
            fig = plt.figure()
            plt.plot(x, np.sin(x))
            st.write(fig)
    elif opt == 'Scatter Plot':
            x = np.random.rand(100)
            y = np.random.rand(100)
            fig = plt.figure()
            plt.scatter(x, y)
            st.write(fig)
    elif opt == 'Histogram':
            data = np.random.randn(1000)
            fig = plt.figure()
            plt.hist(data, bins=30)
            st.write(fig)



 
st.title("🔢 Counter Example")

# Initialize session state variable
if "count" not in st.session_state:
    st.session_state.count = 0

# Button to increase counter
if st.button("➕ Increase"):
    st.session_state.count += 1

# Button to decrease counter
if st.button("➖ Decrease"):
    st.session_state.count -= 1

st.write("Current count:", st.session_state.count)

st.title("📝 User Input Form")
with st.form("user_form") :
    st.text_input("Enter your first name:", key="Firstname")
    st.text_input("Enter your last name:", key="Lastname")
    st.date_input("Select your birth date:", key="birthdate")
    if st.form_submit_button("Submit"):
        st.success("Form submitted successfully!")
        st.write("First Name:", st.session_state.Firstname)
        st.write("Last Name:", st.session_state.Lastname)
        st.write("Birth Date:", st.session_state.birthdate)



# if "registrations" not in st.session_state:
#     st.session_state.registrations = []

# CAPACITY = 5  # max number of bookings

# st.title("Ticket Booking")

# # Check if registration is full
# if len(st.session_state.registrations) >= CAPACITY:
#     st.error("Registration closed — 5 people have already registered.")
#     st.write("### Current Registrations")
#     st.table(st.session_state.registrations)

# else:
#     with st.form("booking_form"):
#         st.text_input("Enter your name:", key="name")
#         st.selectbox("Select your destination:", options=["New York", "London", "Tokyo"], key="destination")
#         st.date_input("Select your travel date:", key="travel_date")
#         if st.form_submit_button("Book Now"):
#             st.success("🎉 Ticket booked successfully!")
#             st.write("Name:", st.session_state.name)
#             st.write("Destination:", st.session_state.destination)
#             st.write("Travel Date:", st.session_state.travel_date)
#         elif st.form_submit_button("Cancel"):
#             st.warning("❌ Booking cancelled.")
#         elif st.form_submit_button("Reset"):
#             st.session_state.name = ""
#             st.session_state.destination = "New York"
#             st.session_state.travel_date = dt.today()
#             st.info("🔄 Form reset.")
#         else:
#             st.write("Please fill out the form to book your ticket.")
        
#     st.write("Current Registrations")
#     if st.session_state.registrations:
#         st.table(st.session_state.registrations)




if "registrations" not in st.session_state:
    st.session_state.registrations = []

CAPACITY = 5  # max number of bookings

st.title("Ticket Booking")

# Check if registration is full
if len(st.session_state.registrations) >= CAPACITY:
    st.error("Registration closed — 5 people have already registered.")
    st.write("### Current Registrations")
    st.table(st.session_state.registrations)

else:
    with st.form("booking_form"):
        st.text_input("Enter your name:", key="name")
        st.selectbox("Select your destination:", options=["New York", "London", "Tokyo"], key="destination")
        st.date_input("Select your travel date:", key="travel_date")

        if st.form_submit_button("Book Now"):
            # Save booking in session state
            booking = {
                "Name": st.session_state.name,
                "Destination": st.session_state.destination,
                "Travel Date": st.session_state.travel_date
            }
            st.session_state.registrations.append(booking)

            st.success("Ticket booked successfully!")
            st.write("Name:", st.session_state.name)
            st.write("Destination:", st.session_state.destination)
            st.write("Travel Date:", st.session_state.travel_date)    

        elif st.form_submit_button("Reset"):
            # st.session_state.name = " "
            # st.session_state.destination = "New York"
            # st.session_state.travel_date = dt.today()
            st.info("Form reset.")

        else:
            st.write("Please fill out the form to book your ticket.")

    st.write("### Current Registrations")
    if st.session_state.registrations:
        st.table(st.session_state.registrations)










import streamlit as st

st.title("🎯 User Profile")

# Text input bound to session state
st.text_input("Enter your name:", key="username")

# Slider bound to session state
st.slider("Select your age:", 0, 100, 25, key="age")

st.write("👤 Name:", st.session_state.username)
st.write("🎂 Age:", st.session_state.age)


import streamlit as st

st.title("🔐 Login Page")

if "authenticated" not in st.session_state:
    st.session_state.authenticated = False

username = st.text_input("Username")
password = st.text_input("Password", type="password")

if st.button("Login"):
    if username == "admin" and password == "1234":
        st.session_state.authenticated = True
        st.success("✅ Login successful! Go to Dashboard page.")
    else:
        st.error("❌ Invalid credentials")


import streamlit as st

st.title("📊 Dashboard")

if "authenticated" not in st.session_state or not st.session_state.authenticated:
    st.warning("Please login from the main page first.")
else:
    st.success("Welcome to your dashboard, Admin!")



st.title("🛒 Simple Shopping Cart")

# Initialize session state
if "cart" not in st.session_state:
    st.session_state.cart = []

products = ["Laptop", "Headphones", "Keyboard", "Mouse"]

# Add to cart
product = st.selectbox("Select a product:", products)
if st.button("Add to Cart"):
    st.session_state.cart.append(product)

# Display cart
st.subheader("Your Cart")
if st.session_state.cart:
    for i, item in enumerate(st.session_state.cart, start=1):
        st.write(f"{i}. {item}")
else:
    st.write("🛍️ Cart is empty.")

# Clear cart
if st.button("Clear Cart"):
    st.session_state.cart = []
