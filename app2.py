import streamlit as st
from gtts import gTTS
from io import BytesIO
import base64
from PIL import Image
import easyocr
import cv2
import numpy as np

# Function to convert text to speech
def text_to_speech(text, lang='en'):
    tts = gTTS(text=text, lang=lang)
    fp = BytesIO()
    tts.write_to_fp(fp)
    return fp

# Function to extract text from image using EasyOCR
def image_to_text(image):
    # Convert the image to an array (for easyocr)
    image_np = np.array(image)

    # Initialize the easyocr reader
    reader = easyocr.Reader(['en'])

    # Perform text extraction
    result = reader.readtext(image_np)

    # Extract the text from the result
    extracted_text = ""
    for (bbox, text, prob) in result:
        extracted_text += text + " "
    
    return extracted_text.strip()

# Streamlit UI
st.title("Text to Speech Converter")

# Image upload section
uploaded_image = st.file_uploader("Upload an image", type=["png", "jpg", "jpeg"])

if uploaded_image is not None:
    # Display the uploaded image
    image = Image.open(uploaded_image)
    st.image(image, caption="Uploaded Image", use_column_width=True)
    
    # Extract text from the image
    extracted_text = image_to_text(image)
    
    if extracted_text:
        st.write(f"Extracted Text: {extracted_text}")
    else:
        st.write("No text found in the image.")

# Text input Box
text_input = st.text_area("Enter Text", value=extracted_text if uploaded_image else "")

# Language selection dropdown
language = {'English': 'en', 'Hindi': 'hi', 'French': 'fr', 'German': 'de', 'Russian': 'ru'}

selected_language = st.selectbox("Select language:", list(language.keys()))

if st.button("Convert to Speech"):
    # Use the input text (extracted from image or manually entered)
    text_to_convert = text_input

    if text_to_convert.strip():
        # Convert text to speech
        lang_code = language[selected_language]
        speech_fp = text_to_speech(text_to_convert, lang=lang_code)

        # Play the speech
        st.audio(speech_fp, format='audio/mpeg', start_time=0)

        # Provide a download link for the audio file
        b64 = base64.b64encode(speech_fp.getvalue()).decode()
        href = f'<a href="data:audio/mpeg;base64,{b64}" download="speech.mp3">Download Audio</a>'
        st.markdown(href, unsafe_allow_html=True)
    else:
        st.warning("Please enter or extract some text to convert to speech.")
