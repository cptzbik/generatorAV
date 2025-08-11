import streamlit as st

st.title("Przesyłanie i odsłuch pliku audio oraz wideo")

audio_file = st.file_uploader("Wybierz plik audio", type=["mp3", "wav", "ogg"])
if audio_file is not None:
    st.audio(audio_file, format='audio/mp3')
    st.success("Plik audio został przesłany i jest gotowy do odsłuchu.")

video_file = st.file_uploader("Wybierz plik wideo", type=["mp4", "mov", "avi"])
if video_file is not None:
    st.video(video_file)
    st.success("Plik wideo został przesłany i jest gotowy do wyświetlenia.")