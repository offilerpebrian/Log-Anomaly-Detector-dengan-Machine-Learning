# 🧠 ThreatHuntAI — Log Anomaly Detector

## 📖 Deskripsi
**ThreatHuntAI** adalah mini project untuk mendeteksi **anomali pada log aktivitas pengguna** menggunakan **unsupervised machine learning**.  
Project ini meniru konsep **SIEM + UEBA (User & Entity Behavior Analytics)** dalam bentuk sederhana.  

Cocok untuk belajar dasar **log analysis**, **threat hunting**, dan **anomaly detection** dalam **cyber security**.

---

## ✨ Fitur
- Membaca log sederhana (timestamp, user, action, ip).  
- Mengekstraksi fitur dasar: jam akses, login gagal/sukses, panjang username, nilai IP.  
- Menggunakan **Isolation Forest** untuk mendeteksi perilaku abnormal.  
- Menandai event sebagai **Normal** atau **Suspicious**.  

---

## 🛠 Persyaratan
- Python 3.8+  
- Dependensi:
  ```bash
  pip install scikit-learn pandas
