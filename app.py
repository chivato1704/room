import streamlit as st
import random
from gtts import gTTS
from io import BytesIO

if "inventory" not in st.session_state:
    st.session_state.inventory = []
    st.session_state.current_location = "Zimmer"
    st.session_state.game_over = False

st.title("80er Jahre Retro-Abenteuer")
st.image("illustration.png.JPG", caption="Dein 80er-Jahre-Kinderzimmer")

def text_to_speech(text):
    tts = gTTS(text=text, lang='de')
    fp = BytesIO()
    tts.write_to_fp(fp)
    fp.seek(0)
    return fp

def process_command(command):
    cmd = command.lower()
    if "schrank" in cmd or "kleiderschrank" in cmd:
        return "Du öffnest den Holzschrank. Darin hängen verwaschene Jeans und Cordjacken."
    elif "schreibtisch" in cmd or "tisch" in cmd:
        return "Auf dem Schreibtisch stapeln sich Comics. Ein kleiner Röhrenfernseher flimmert leise."
    elif "bett" in cmd:
        return "Das Bett ist total ungemacht. Die Bettdecke ist völlig zerknüllt."
    else:
        return "Das klappt leider nicht."

audio_value = st.audio_input("Sprich deinen Befehl: Was möchtest du tun?")

if audio_value:
    st.audio(audio_value)
    st.write("Verarbeite Audio...")
    # Hier würde die echte Transkription stattfinden, behelfsweise simulieren wir Text
    user_input = "schrank" 
    response = process_command(user_input)
    st.write(response)
    
    audio_response = text_to_speech(response)
    st.audio(audio_response, format="audio/mp3")
``` Lade die Datei wieder auf GitHub hoch.
