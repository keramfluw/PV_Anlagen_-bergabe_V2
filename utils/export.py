
import streamlit as st
import pandas as pd

def export_pdf(data):
    st.success("PDF-Export erfolgreich (Platzhalter)")

def export_csv(data):
    df = pd.DataFrame([data])
    csv = df.to_csv(index=False).encode("utf-8")
    st.download_button("CSV herunterladen", csv, "dokumentation.csv", "text/csv")
