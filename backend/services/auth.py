# File: backend/services/auth.py

from flask import Flask, request, jsonify
from flask_cors import CORS # <--- DÒNG BỔ SUNG
import json
import os

app = Flask(__name__)
CORS(app) # <--- DÒNG BỔ SUNG: Kích hoạt CORS cho ứng dụng

# Định nghĩa đường dẫn tuyệt đối đến file account.json (GIỮ NGUYÊN)
BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ACCOUNT_FILE = os.path.join(BASE_DIR, 'backend', 'DB', 'account.json')

def load_accounts():
    """Tải dữ liệu tài khoản từ account.json."""
    try:
        with open(ACCOUNT_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"Lỗi: Không tìm thấy file {ACCOUNT_FILE}")
        return []
    except json.JSONDecodeError:
        print(f"Lỗi: File {ACCOUNT_FILE} không hợp lệ (JSONDecodeError)")
        return []

@app.route('/api/login', methods=['POST'])
def login():
    data = request.get_json()
    
    # Thêm in ra dữ liệu nhận được để dễ debug
    print(f"Nhận dữ liệu từ Frontend: {data}") 
    
    # ... (Phần logic còn lại giữ nguyên) ...
    username = data.get('username')
    password = data.get('password')

    if not username or not password:
        return jsonify({"success": False, "message": "Vui lòng nhập đầy đủ tên người dùng và mật khẩu."}), 400

    accounts = load_accounts()

    user = next((acc for acc in accounts if acc["username"] == username and acc["password"] == password), None)

    if user:
        return jsonify({"success": True, "message": "Đăng nhập thành công!", "role": user['role']}), 200
    else:
        return jsonify({"success": False, "message": "Tên người dùng hoặc mật khẩu không đúng."}), 401

# Chạy Flask app
if __name__ == '__main__':
    app.run(debug=True, port=5000)