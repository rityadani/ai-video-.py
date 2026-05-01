import streamlit as st
import os
import sys

# UI setup
st.set_page_config(page_title="AI Video Generator", page_icon="🎬", layout="centered")

# Custom CSS for "WOW" factor
st.markdown("""
    <style>
    .main {
        background-color: #0e1117;
    }
    .stButton>button {
        width: 100%;
        border-radius: 5px;
        height: 3em;
        background-color: #ff4b4b;
        color: white;
        font-weight: bold;
    }
    </style>
    """, unsafe_allow_html=True)

st.title("🎬 AI Video Generator")
st.write("Enter your scenes separated by commas (e.g., 'boy in park, girl in room')")

text = st.text_input("Story Scenes", placeholder="boy in park, girl in room")

if st.button("Generate Video"):
    if text:
        with st.spinner("Generating frames..."):
            # Using sys.executable to ensure we use the same python env
            python_path = sys.executable
            os.system(f'"{python_path}" main.py "{text}"')
        
        with st.spinner("Stitching video..."):
            os.system(f'"{python_path}" video.py')
            
        st.success("✨ Video Generated Successfully!")
        
        video_path = "output/video.mp4"
        if os.path.exists(video_path):
            with open(video_path, 'rb') as v_file:
                st.video(v_file.read())
            
            with open(video_path, "rb") as file:
                st.download_button(
                    label="Download Video",
                    data=file,
                    file_name="generated_video.mp4",
                    mime="video/mp4"
                )
    else:
        st.warning("Please enter some scenes first!")
