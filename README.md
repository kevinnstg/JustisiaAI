# Justisia AI

Justisia AI adalah sistem pendukung keputusan (DSS) berbasis web yang menggunakan Kecerdasan Buatan (AI) dan Natural Language Processing (NLP) untuk merekomendasikan pasal KUHP berdasarkan cerita kronologi kejadian sehari-hari.

## Fitur Utama

*   **Input Kronologi Natural**: Pengguna dapat memasukkan cerita kejadian menggunakan bahasa sehari-hari.
*   **Rekomendasi Pasal**: Menganalisis teks dan menampilkan 3 rekomendasi pasal teratas beserta tingkat keyakinan (confidence score).
*   **Kamus Hukum**: Penjelasan istilah hukum untuk orang awam.
*   **Admin Panel**: Fitur untuk mengunggah dataset baru dan melatih ulang model AI.

## Teknologi

*   **Backend**: Python (Flask)
*   **AI/ML**: Scikit-learn (Naive Bayes), Sastrawi (Indonesian NLP)
*   **Database**: SQLite
*   **Frontend**: HTML, CSS, JavaScript

## Instalasi

1.  Pastikan Python sudah terinstall.
2.  Install library yang dibutuhkan:
    ```bash
    pip install -r requirements.txt
    ```

## Cara Menjalankan

1.  Jalankan aplikasi:
    ```bash
    python app.py
    ```
2.  Buka browser dan akses: `http://127.0.0.1:5000`

## Struktur Project

*   `app.py`: File utama aplikasi Flask.
*   `model_engine.py`: Logika AI (preprocessing, training, prediksi).
*   `database.py`: Manajemen database SQLite.
*   `templates/`: File HTML.
*   `static/`: File CSS dan JavaScript.
*   `models/`: Tempat penyimpanan model yang sudah dilatih.
*   `uploads/`: Tempat penyimpanan file CSV yang diunggah.
