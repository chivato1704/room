import streamlit as st
from gtts import gTTS
from io import BytesIO

if "inventory" not in st.session_state:
    st.session_state.inventory = []
    st.session_state.current_location = "Zimmer"
    st.session_state.game_over = False

st.title("80er Jahre Retro-Abenteuer")
st.image("illustration.png.JPG", caption="Dein 80er-Jahre-Kinderzimmer")

def text_to_speech(text):
    tts = gTTS(text=text, lang="de")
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
        return None

# Schnelle Aktion direkt auf das Bett
bett_clicked = st.button("🛏️ Bett untersuchen")

# Option 1: Texteingabe
text_input = st.text_input("Befehl eintippen (z. B. Schrank, Schreibtisch, Bett):")

# Option 2: Optionale Spracheingabe
audio_value = st.audio_input("Oder Befehl einsprechen:")

user_input = None

if bett_clicked:
    user_input = "bett"
elif audio_value:
    st.write("Audio wird verarbeitet...")
    # Platzhalter für echte Spracherkennung (Speech-to-Text)
    user_input = "schrank"
elif text_input:
    user_input = text_input

if user_input:
    response = process_command(user_input)
    if response:
        st.write(response)
        audio_response = text_to_speech(response)
        st.audio(audio_response, format="audio/mp3", autoplay=True)
    else:
        st.write("Das klappt leider nicht.")
