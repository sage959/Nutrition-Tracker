import streamlit as st
#from dotenv import load_dotenv
import os
from PIL import Image
import google.generativeai as genai

genai.configure(api_key="AIzaSyAZkl5WmOOF0_u-NU76Z4DT5CfG8VeUM2Q")


# Load environment variables
#load_dotenv()

# Configure Gemini
#genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

# Create model ONCE
model = genai.GenerativeModel("gemini-2.5-flash")

def get_gemini_response(prompt, image):
    response = model.generate_content([prompt, image])
    return response.text

st.set_page_config(
    page_title="Nutrition Tracker with Gemini Pro Vision",
    layout="wide"
)

st.title("🍽️ Nutrition Tracker with Gemini Pro Vision")
st.header("Upload an image of your meal to get nutritional insights")

uploaded_file = st.file_uploader(
    "Choose a food image...",
    type=["jpg", "jpeg", "png"]
)

image = None
if uploaded_file:
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Meal Image", use_column_width=True)

prompt = st.text_input(
    "Enter your prompt:",
    "Provide detailed nutritional information including calories, macronutrients, vitamins, and proteins."
)

if st.button("Analyze Meal"):
    if image is None:
        st.error("Please upload a meal image first.")
    else:
        with st.spinner("Analyzing your meal..."):
            response = get_gemini_response(prompt, image)
        st.subheader("Nutritional Information")
        st.write(response)
