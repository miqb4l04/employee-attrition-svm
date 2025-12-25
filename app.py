import streamlit as st
import numpy as np
import pickle

model = pickle.load(open("svm_model.pkl", "rb"))
scaler = pickle.load(open("scaler.pkl", "rb"))

st.title("Prediksi Karyawan Resign")

age = st.slider("Umur", 18, 60)
income = st.number_input("Gaji Bulanan", min_value=1000)
years = st.slider("Lama Bekerja (Tahun)", 0, 40)
job_satisfaction = st.slider("Kepuasan Kerja (1–4)", 1, 4)

if st.button("Prediksi"):
    data = np.array([[age, income, years, job_satisfaction]])
    data = scaler.transform(data)
    result = model.predict(data)

    if result[0] == 1:
        st.error("Karyawan Berpotensi Resign")
    else:
        st.success("Karyawan Berpotensi Bertahan")
