# 🏦 End-to-End Credit Risk Prediction System

Bu proje, bir makine öğrenmesi modelinin sadece bir analiz aracı olmaktan çıkıp; **Backend, Frontend ve Veritabanı** katmanlarıyla nasıl entegre bir yazılım sistemine dönüştürülebileceğini göstermek amacıyla geliştirilmiştir.

## 🎯 Projenin Amacı ve Kapsamı
Bu çalışmanın temel odak noktası çok karmaşık bir veri bilimi problemi çözmek veya ileri seviye, profesyonel bir kullanıcı arayüzü tasarlamak **değildir**. 

Asıl amaç, modern bir yazılım mimarisinin temel bileşenlerini basit ama sağlam bir köprüyle birbirine bağlamaktır:
* **Makine Öğrenmesi:** Eğitilmiş bir modelin (Random Forest) canlı sisteme entegrasyonu.
* **Backend (FastAPI):** Veri işleme, model tahmini ve API yönetimi.
* **Frontend (Streamlit):** Kullanıcı etkileşimi için hafif, hızlı ve işlevsel bir arayüz.
* **Database (MySQL):** Tahmin sonuçlarının ve müşteri bilgilerinin kalıcı olarak saklanması.

Bu proje; verinin arayüzden girip modelden geçtiği ve sonuçların veritabanına kaydedildiği **uçtan uca (End-to-End) bir sistem döngüsü** kurma becerisini sergilemektedir.

---

## 🛠️ Teknoloji Yığını
* **Programlama Dili:** Python
* **Backend Framework:** FastAPI
* **Frontend Framework:** Streamlit
* **Veritabanı:** MySQL
* **Kütüphaneler:** Pandas, NumPy, Scikit-Learn, Pydantic, PyMySQL

---

## 🚀 Kurulum ve Kullanım

### 1. Kütüphanelerin Yüklenmesi
Sistem gereksinimlerini tek bir komutla kurabilirsiniz:
```bash
pip install -r requirements.txt

2. Veritabanı Yapılandırması
MySQL Workbench uygulamasını açın.
Proje klasörü içindeki mySQL/credit-risk-api.sql dosyasındaki sorguları çalıştırarak prediction_logs tablosunu oluşturun.

3. Güvenlik ve Çevre Değişkenleri (.env)
Projenin ana dizininde .env isimli bir dosya oluşturun.
Dosya içerisine aşağıdaki satırı ekleyerek kendi MySQL şifrenizi tanımlayın:
DB_PASSWORD=senin_mysql_sifren
Not: Güvenlik nedeniyle .env dosyası GitHub'a yüklenmemiştir; her kullanıcının bu dosyayı yerelde oluşturması gerekir.

4. Uygulamanın Başlatılması
Sistemi çalıştırmak için iki ayrı terminal sekmesi kullanın:

Backend (API) Sunucusu:
python -m uvicorn api:app --reload
Frontend (Streamlit) Arayüzü:
python -m streamlit run frontend.py
