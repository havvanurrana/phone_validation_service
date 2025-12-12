
# TÜRKÇE
# 📞 Telefon Numarası Doğrulama Servisi – Mikroservis Mimarisi

Bu proje, Web Teknolojileri dersi kapsamında verilen “Telefon Numarası Doğrulama Servisi” ödevi için hazırlanmıştır.
Amaç, verilen matematiksel kurallara göre 6 basamaklı telefon numaralarını doğrulayan,
kullanıcı kayıtlarını MySQL veritabanına işleyen,
frontend–backend–database olmak üzere 3 ayrı container içinde çalışan mikroservis mimarisi oluşturmaktır.

## 🧠 1. Matematiksel Doğrulama Kuralları

Bir telefon numarasının geçerli sayılabilmesi için aşağıdaki kurallara uyması gerekir:

1. Numarada en az 1 tane 0 olmayan rakam bulunmalıdır.
2. İlk üç basamağın toplamı = Son üç basamağın toplamı
  (a1 + a2 + a3 = a4 + a5 + a6)
3. Tek indeksli basamakların toplamı = Çift indeksli basamakların toplamı
  (a1 + a3 + a5 = a2 + a4 + a6)

Örnek geçerli numara: 054153

## ️ 2. Proje Mimarisi

Proje 3 ayrı container’dan oluşmaktadır:

Servis	Açıklama
API (Flask)	Telefon doğrulama ve kayıt işlemleri
MySQL	Kullanıcı kayıtları için veritabanı
Frontend (Nginx + HTML/CSS/JS)	Kullanıcı kayıt formu

Servislerin tamamı Docker ağı üzerinde birbirine bağlıdır.

## 📁 3. Proje Klasör Yapısı
````
project-root/
│ docker-compose.yml
│ README.md
│
├── api/
│   ├── app.py
│   ├── models/
│   ├── services/
│   ├── Dockerfile
│   └── requirements.txt
│
├── frontend/
│   ├── index.html
│   ├── styles.css
│   ├── img/
│   └── Dockerfile
│
└── db/
    └── (opsiyonel init.sql)
```` 

## 🔌 4. Nasıl Çalıştırılır?
✔️ 1. Tüm sistemi docker-compose ile başlat:
docker-compose up --build


Başarılı çalıştırma sonrası:

- Frontend → http://localhost:8080

- API → http://localhost:5000/api/

- MySQL → 3307 portundan çalışır

## 🌐 5. API Endpoint’leri
 1. Telefon Doğrulama

````
POST /api/phone/validate

{ "number": "054153" }

Response:
{
  "number": "054153",
  "rules": {
    "hasNonZeroDigits": true,
    "sumFirstEqualIsLast": true,
    "sumEqualOddIsEven": true
  },
  "isValid": true
}
`````
 2. Kullanıcı Kaydı
````
POST /api/registration
{
  "name": "Ali",
  "email": "ali@example.com",
  "phone": "054153",
  "password": "1234"
}
Success Response – 201 Created:
{
  "status": "accepted",
  "message": "Kayıt başarıyla oluşturuldu",
  "data": {
    "id": 1,
    "name": "Ali",
    "email": "ali@example.com",
    "phone": "054153",
    "created_at": "2025-12-12T12:40:00"
  }
}
Invalid Number – 422 Unprocessable Entity:
{
  "status": "denied",
  "message": "Geçersiz telefon numarası. Lütfen yeni bir numara deneyin.",
  "isValid": false
}
````
3.  Geçerli Telefon Numarası Sayısı
````
GET /api/phone/count:
{ "count": 6699 }
````
**Bu sayı kasabadaki kurallara uyan teorik tüm geçerli numaraları ifade eder (veritabanındaki kayıtları değil).**

## 🗄️ 6. MySQL Veritabanı Tasarımı
````
Tablo: registrations

Alan	Tip
id	INT AUTO_INCREMENT PRIMARY KEY
name	VARCHAR(100)
email	VARCHAR(150)
phone	CHAR(6) UNIQUE
created_at	DATETIME DEFAULT CURRENT_TIMESTAMP
````
**Tüm bağlantı bilgileri .env veya environment değişkenleriyle yönetilir.**

## 🎨 7. Frontend

Frontend statik HTML/CSS/JS ile geliştirilmiştir ve Nginx ile container içinde sunulur.

Kullanıcıdan:

- Ad–Soyad

- E-posta

- Telefon (6 basamak)

- Şifre

bilgilerini alır ve */api/registration* endpoint'ine gönderir.

- Kaydın başarılı olup olmadığı verilen cevapta belirtilir.

- Kasaba temasına uygun tahta form, kasaba arkaplanı ve görseller kullanılmıştır.

## 🐳 8. Docker Mimarisi
📌 docker-compose.yml içerir:

- db servisi (MySQL 8.0, volume destekli)

- api servisi (Flask backend)

- frontend servisi (Nginx ile statik site)

API, çalışmak için db servisini bekler (depends_on + healthcheck).


## 🎯 9. Sonuç

Bu proje, mikroservis yaklaşımıyla çalışan bir telefon doğrulama sistemi geliştirmeyi,
Docker üzerinde bağımsız servisleri ayağa kaldırmayı ve API–frontend entegrasyonunu göstermektedir.
#   ENGLISH
# 📞 Phone Number Verification Service – Microservice Architecture Project
## 🧩 Project Overview

This project implements a microservice-based architecture designed to validate fictional town phone numbers that must follow strict mathematical rules.
The system includes:

- A Backend API (Flask)

- A MySQL Database

- A Frontend Web Interface

All services run inside Docker containers, orchestrated with docker-compose.

Users can:

- Validate phone numbers

- Register with name, email, and phone

- View a UI styled as a themed village environment

- Interact with services through a RESTful API

## 📐 1. Mathematical Rules for Phone Numbers

1. Every phone number in the fictional village must be exactly 6 digits and must satisfy:
    Must contain at least one non-zero digit

2. Sum of first three digits = sum of last three digits

3. Sum of digits in odd positions = sum of digits in even positions

- Example valid number: 054153

- These rules are implemented in the backend service.

## ⚙️ 2. Technologies Used
- **Backend**

1. Python (Flask)

2. Flask-CORS

3. SQLAlchemy ORM

4. PyMySQL

- **Database**

1. MySQL 8

- **Frontend**

1. HTML/CSS/JavaScript

- Custom theme ("village / wooden style")


- **Containerization**

1. Docker & Docker Compose

## 🌐 3. Backend API Endpoints
````
 POST /api/phone/validate
Request:
{
  "number": "054153"
}
Response:
{
  "number": "054153",
  "rules": {
    "hasNonZeroDigits": true,
    "sumFirstEqualLast": true,
    "sumOddEqualsEven": true
  },
  "isValid": true
}
````
````
POST /api/registration
Request:
{
  "name": "Ali Veli",
  "email": "ali@example.com",
  "phone": "054153"
}
Successful Response (201 Created):
{
  "status": "accepted",
  "message": "Registration successful.",
  "data": {
    "id": 1,
    "name": "Ali Veli",
    "email": "ali@example.com",
    "phone": "054153",
    "created_at": "2025-12-12T12:34:56"
  }
}
````
````
GET /api/phone/count
Example Response:
{
  "count": 6699
}
````
## 🗄️ 4. Database Structure
````
Table name: registrations

Column	Type	Notes
id	INT	Primary key, auto-inc
name	VARCHAR(100)	Not null
email	VARCHAR(150)	Not null
phone	CHAR(6)	Unique, not null
created_at	TIMESTAMP	Default: CURRENT_TIMESTAMP
````
## 🏗️ 5. Project Folder Structure
````
project-root/
│── api/
│   ├── app.py
│   ├── models/
│   ├── services/
│   └── Dockerfile
│── frontend/
│   ├── index.html
│   ├── styles.css
│   ├── images/
│   └── Dockerfile
│── docker-compose.yml
│── README.md
````
## 🐳 6. Docker – How to Run the Project

- Make sure Docker is installed.

- Start all services:
docker-compose up --build

- This starts:

1. MySQL
2. API service
3. Frontend (served via Nginx)

- **Access URLs**:

1. Frontend	http://localhost:8080

2. Backend API	http://localhost:5000/api/

## 🎨 7. Frontend UI

**The frontend includes**:

- A wooden-textured form design

- A themed background resembling a small village

- Dynamic success/error messages

- Integration with /api/registration

***This improves user experience and earns bonus points for design creativity.***
## 🧪 8. Example Testing
````
Validate a number:
curl -X POST http://localhost:5000/api/phone/validate \
  -H "Content-Type: application/json" \
  -d '{"number": "054153"}'

Register a user:
curl -X POST http://localhost:5000/api/registration \
  -H "Content-Type: application/json" \
  -d '{"name":"Ali", "email":"ali@example.com", "phone":"054153"}'

````