
import streamlit as st
from utils.validation import validate_inputs
from utils.export import export_pdf, export_csv

st.set_page_config(page_title="PV-Dokumentation", layout="wide")

kundentyp = st.sidebar.selectbox("Kundentyp wählen", ["B2C", "B2B"])
st.sidebar.markdown("## Navigation")
seite = st.sidebar.radio("Modul", ["Kundendaten", "Technik", "Protokolle", "Export"])

if "daten" not in st.session_state:
    st.session_state.daten = {}

if seite == "Kundendaten":
    st.header("Kundendaten")
    st.session_state.daten["name"] = st.text_input("Kundenname")
    st.session_state.daten["adresse"] = st.text_input("Adresse")
    st.session_state.daten["projekt_id"] = st.text_input("Projekt-ID")

elif seite == "Technik":
    st.header("Technische Details")
    st.session_state.daten["wechselrichter"] = st.text_input("Wechselrichter-Typ")
    st.session_state.daten["speicher"] = st.text_input("Speicher-Typ")
    st.session_state.daten["softwareversion"] = st.text_input("Softwareversion")
    st.session_state.daten["seriennummern"] = st.text_area("Seriennummern")

elif seite == "Protokolle":
    st.header("Protokolle & Nachweise")
    st.session_state.daten["vde_protokoll"] = st.file_uploader("VDE-Protokoll (PDF)")
    st.session_state.daten["einliniendiagramm"] = st.file_uploader("Einliniendiagramm")
    st.session_state.daten["mastR"] = st.text_input("MaStR-ID")

elif seite == "Export":
    st.header("Export")
    if validate_inputs(st.session_state.daten):
        if st.button("PDF exportieren"):
            export_pdf(st.session_state.daten)
        if st.button("CSV exportieren"):
            export_csv(st.session_state.daten)
    else:
        st.warning("Bitte alle Pflichtfelder ausfüllen und gültige Daten eingeben.")
