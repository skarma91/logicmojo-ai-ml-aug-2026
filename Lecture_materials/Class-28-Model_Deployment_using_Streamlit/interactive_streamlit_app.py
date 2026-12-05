import streamlit as st

st.title("Interactive Streamlit Application")
st.header("Examples of stremlit inputs")

st.markdown("---")

# text inputs

name = st.text_input("Enter your name", "Type here...")

surname = st.text_input("Enter your surname", "Type here...")

# button

status = st.button("Submit")

if status:
    st.subheader(f"Hello {name} {surname}, Welcome to my app!")

st.markdown("---")

st.write("Now enter some details about yourself")

# radio button (single option selection) (returns a string)

gender = st.radio("Select Gender: ", ('Male', 'Female','prefer not to disclose'))

# Selection box (single option drop down) (returns a string)

education_level = st.selectbox("Select your highest education level: ", ('High School', 'Bachelors', 'Masters', 'PhD', 'Others'))

if education_level == 'Others':
    education_level = st.text_input("Please specify your education level: ")

# multi-selection box (multiple option selection) (returns a list)

hobbies = st.multiselect("Select your hobbies: ", ('Reading', 'Traveling', 'Sports', 'Music', 'Photography', 'Painting', 'Cooking', 'Gaming'))

st.write(f"Selected hobbies: {hobbies}")

# Slider 

age = st.slider("Select your age in years", min_value = 10.0, max_value=70.0, step=1.0, value=25.0)

st.info(f"Your age is {age} years")

# Checkbox (returns a boolean value)

smoker = st.checkbox("Do you smoke? check if yes")

if smoker:
    st.warning("Smoking is injurious to health. Please consider quitting.")