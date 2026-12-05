# pip install streamlit

import streamlit as st
import numpy as np
import pandas as pd

# Title
st.title("Basic streamlit application")

# Header
st.header("This is a demo")

# Subheader
st.subheader("Welcome to my app")

# Markdowns

st.markdown("---")

st.markdown("# This is markdown header-1")
st.markdown("## This is markdown header-2")
st.markdown("### This is markdown header-3")

st.markdown("---")

# Mathematical Equation

st.markdown("$$ E = mc^2 $$")

st.latex(r''' y = \frac{1}{\sqrt{2\pi\sigma^2}} e^{-\frac{(x-\mu)^2}{2\sigma^2}} ''')

# write method
st.write("This is just a text. It is a demo for write method.")

# You can use the streamlit.write method to display various types of data, including text, dataframes, charts, and more. 
# It is a versatile function that can handle different types of content and formats.

data = np.random.randn(10,2)
df = pd.DataFrame(data, columns=['A', 'B'])

st.write(df)

st.markdown("---")

# Displaying Images

from PIL import Image

img = Image.open("./lm10.jpeg")

col1, col2 = st.columns([6, 4])

with col1:
    st.image(img, caption="This is the image of lm10", width='content')

with col2:
    st.text("Hi, I am Lionel Messi. I played for argentina. I also played for FC Barcelon and. I am considered as one of the best football players in the world. I have won many awards and accolades for my performance on the field. I am also known for my humility and sportsmanship. I am grateful to my fans for their support and love.")