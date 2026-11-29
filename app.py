import streamlit as st
import random

# Initialer Game-Zustand im Kinderzimmer
if "inventory" not in st.session_state:
    st.session_state.inventory = []
    st.session_state.current_location = "Zimmer"
    st.session_state.game_over = False

st.title("80er Jahre Retro-Abenteuer")

# Bild des Zimmers anzeigen
st.image("visual_illustration_942296962277740346.png", caption="Dein 80er-Jahre-Kinderzimmer")

# Sprach- und Eingabebereich
user_input = st.text_input("Was möchtest du tun?")

def process_command(command):
    cmd = command.lower()
    if "schrank" in cmd or "kleiderschrank" in cmd:
        return "Du öffnest den Holzschrank. Darin hängen verwaschene Jeans und Cordjacken. Auf dem Boden liegt ein alter Fußball."
    elif "schreibtisch" in cmd or "tisch" in cmd:
        return "Auf dem Schreibtisch stapeln sich Comics und Kassetten. Ein kleiner Röhrenfernseher mit angeschlossenem Atari flimmert leise."
    elif "bett" in cmd:
        return "Das Bett ist total ungemacht. Die Star-Wars-Bettdecke ist völlig zerknüllt."
    elif "boden" in cmd or "teppich" in cmd:
        return "Überall liegen Socken, Matchbox-Autos und Posterrollen verstreut."
    elif "fussball" in cmd or "ball" in cmd:
        return "Du nimmst den Fußball. Perfekt für eine Runde Kicken draußen mit den Freunden!"
    else:
        return "Das klappt leider nicht."

if st.button("Befehl ausführen") and user_input:
    response = process_command(user_input)
    st.write(response)
