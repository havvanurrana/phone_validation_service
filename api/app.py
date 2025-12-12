from flask import Flask, request, jsonify
from flask_cors import CORS
from services.validator import validate_phone_number
import os
from models.registration import db , Registration

app =Flask(__name__)
CORS(app)
@app.route('/api/phone/validate', methods =['POST'])
def validate_phone():
    data =request.get_json()
    if not data or "number" not in data:
        return jsonify({"error": "numara verisini girin!"}), 400

    number =data["number"]
    result = validate_phone_number(number)

    if len(number) !=6 or not number.isdigit():
        return jsonify({"error": "numara 6 basamaklı ve sadece rakamlardan oluşmalıdır"}), 400

    return jsonify(result),200

@app.route('/api/registration',methods=['POST'])
def register_user():
    data=request.get_json()
    if not data:
        return jsonify({"error": "numara verisi json formatında olmalı"}),400

    req_fields=["phone", "email", "password", "name"]
    for field in req_fields:
        if field not in data:
            return jsonify({"error": f"'{field}' verisini girin!"}), 400

    name=data["name"]
    email=data["email"]
    password =data["password"]
    phone=data["phone"]

    if len(phone) !=6 or not phone.isdigit():
        return jsonify({
            "status": "denied",
            "message": "telefon numarası 6 basamaklı olmalı",
            "isValid": False
        }),400

    validation =validate_phone_number(phone)
    if not validation["isValid"]:
        return jsonify({
            "status": "denied",
            "message": "telefon numarası eşsiz bir değer olmalı",
            "isValid": False
        }),422

    existing = Registration.query.filter_by(phone=phone).first()
    if existing:
        return jsonify({
            "status": "denied",
            "message": " Bu telefon numarası zaten kayıtlı",
            "isValid": True
        }),409

    new_user =Registration(
        name = name,
        email = email,
        phone = phone
    )

    db.session.add(new_user)
    db.session.commit()

    return jsonify({
        "status": " accepted",
        "message": "Kayıt başarıyla oluşturuldu",
        "data": new_user.to_dict()
    }),201

@app.route('/api/phone/count', methods= ['GET'])
def count_valid_numbers():
    count =0
    for i in range(0, 1000000):
        number = f"{i:06d}"

        digits = [int(d) for d in number]

        if not any(d != 0 for d in digits):
            continue

        if sum(digits[:3]) != sum(digits[3:]):
            continue

        if digits[0] + digits[2] + digits[4] != digits[1] + digits[3] + digits[5]:
            continue

        count += 1

    return jsonify({"count": count})


#MYSQL DEĞİŞKENLERİ
DB_HOST = os.getenv("DB_HOST", "localhost")
DB_USER = os.getenv("DB_USER", "phone_user")
DB_PASSWORD = os.getenv("DB_PASSWORD", "user_password")
DB_NAME = os.getenv("DB_NAME", "phone_db")

app.config['SQLALCHEMY_DATABASE_URI'] = (
    f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}/{DB_NAME}"
)
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

with app.app_context():
    db.create_all()
if __name__ == '__main__':
    app.run("0.0.0.0", port=5000)