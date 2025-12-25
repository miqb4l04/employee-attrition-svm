# Employee Attrition Prediction using Support Vector Machine (SVM)

Proyek ini merupakan implementasi kecerdasan buatan berbasis Machine Learning untuk memprediksi apakah seorang karyawan berpotensi resign atau bertahan di perusahaan. Sistem dibangun menggunakan algoritma Support Vector Machine (SVM) dan dideploy dalam bentuk aplikasi web interaktif menggunakan Streamlit. Aplikasi ini memungkinkan pengguna memasukkan data karyawan dan memperoleh hasil prediksi secara langsung.

Permasalahan yang diangkat dalam proyek ini adalah tingginya risiko kerugian perusahaan akibat karyawan resign, seperti biaya rekrutmen dan pelatihan ulang, penurunan produktivitas, serta gangguan operasional. Oleh karena itu, dibutuhkan sebuah sistem prediksi yang dapat membantu perusahaan mengidentifikasi karyawan yang berpotensi resign sejak dini.

Dataset yang digunakan dalam proyek ini berasal dari Kaggle dengan nama IBM HR Analytics Employee Attrition Dataset dan dapat diakses melalui tautan berikut:
https://www.kaggle.com/datasets/pavansubhasht/ibm-hr-analytics-attrition-dataset  
Dataset ini berisi data karyawan yang mencakup informasi demografis, pekerjaan, dan tingkat kepuasan kerja.

Pada implementasi ini digunakan empat fitur numerik utama, yaitu Age (umur karyawan), MonthlyIncome (gaji bulanan), YearsAtCompany (lama bekerja), dan JobSatisfaction (tingkat kepuasan kerja). Target klasifikasi adalah Attrition, dengan nilai 1 menunjukkan karyawan berpotensi resign dan nilai 0 menunjukkan karyawan berpotensi bertahan.

Algoritma yang digunakan adalah Support Vector Machine (SVM) yang termasuk ke dalam supervised learning dan digunakan untuk menyelesaikan permasalahan klasifikasi. Kernel yang digunakan adalah Radial Basis Function (RBF) karena mampu menangani data yang tidak bersifat linear. Untuk mengatasi ketidakseimbangan jumlah data antara kelas resign dan bertahan, digunakan parameter class_weight='balanced' agar model tidak bias terhadap kelas mayoritas.

Pengembangan sistem dilakukan menggunakan bahasa pemrograman Python dengan bantuan library Pandas dan NumPy untuk pengolahan data, Scikit-learn untuk pembangunan model machine learning, serta Streamlit untuk proses deployment aplikasi berbasis web.

Struktur folder proyek adalah sebagai berikut:
Employee_Attrition_SVM/  
app.py  
model.py  
svm_model.pkl  
scaler.pkl  
requirements.txt  
README.md  
data/HR_Attrition.csv  

Untuk menjalankan proyek ini, pastikan Python telah terpasang pada sistem. Selanjutnya, install library yang dibutuhkan dengan menjalankan perintah berikut pada terminal atau command prompt:

pip install pandas numpy scikit-learn streamlit  

Setelah proses instalasi selesai, lakukan pelatihan model dengan menjalankan file model.py menggunakan perintah:

python model.py  

Model dan scaler akan disimpan dalam bentuk file .pkl. Setelah itu, aplikasi dapat dijalankan menggunakan perintah berikut:

streamlit run app.py  

Aplikasi akan terbuka pada browser melalui alamat http://localhost:8501. Pengguna dapat memasukkan data karyawan berupa umur, gaji bulanan, lama bekerja, dan tingkat kepuasan kerja, kemudian menekan tombol prediksi untuk melihat hasil apakah karyawan tersebut berpotensi resign atau bertahan.

Hasil pengujian menunjukkan bahwa model mampu melakukan prediksi status karyawan berdasarkan data input yang diberikan. Dengan adanya aplikasi ini, diharapkan perusahaan dapat memperoleh gambaran awal mengenai risiko karyawan resign sehingga dapat melakukan tindakan preventif.

Kesimpulan dari proyek ini adalah bahwa algoritma Support Vector Machine dapat digunakan untuk memprediksi attrition karyawan dan deployment menggunakan Streamlit memungkinkan sistem untuk digunakan secara interaktif dan mudah dipahami oleh pengguna.

Author:  
Nama: Muhammad Iqbal  
NIM : C2C023080 (Reguler C)
Program Studi: S1 Informatika
