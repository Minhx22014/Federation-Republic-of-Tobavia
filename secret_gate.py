from flask import Blueprint, render_template_string, request
import datetime
import cipher_v1 as c

SECRET_PATH = "/blabla" # Đường dẫn bí mật
bp = Blueprint("secret_gate", __name__)

# 4 mã mục tiêu bro đưa
TARGET_CODES = """DDH-0C(H)-04-70
D-02(H) HDHH-457-0B-0B-01
HH-0C-03 DHHDHDDHH-03-03-02-01-01-04-02-0B-15
DDH-D3-15-0B"""

PAGE = """<!doctype html>
<html lang="vi"><head><meta charset="utf-8">
<meta name="robots" content="noindex,nofollow">
<title>Restricted</title>
<style>
body{font-family:monospace;background:#111;color:#ddd;max-width:600px;margin:2rem auto;padding:0 1rem;}
textarea{width:100%;height:100px;background:#1b1b1b;color:#ddd;border:1px solid #444;padding:.5rem;box-sizing:border-box;}
button{background:#222;color:#ddd;border:1px solid #555;padding:.4rem .8rem;margin-top:.5rem;cursor:pointer;}
.result { font-style: italic; font-size: 12px; color: #888; margin-top: 1rem; }
</style></head><body>
<form method="post">
    <textarea name="text" placeholder="..." required></textarea>
    <button type="submit">OK</button>
</form>
{% if result %}
<div class="result">{{ result }}</div>
{% endif %}
</body></html>"""

@bp.route(SECRET_PATH, methods=["GET", "POST"])
def secret_page():
    result = None
    if request.method == "POST":
        user_input = request.form.get("text", "").strip()
        
        # Chuẩn hóa xuống dòng để so sánh chính xác
        user_input = user_input.replace('\r\n', '\n').replace('\r', '\n')
        target_codes = TARGET_CODES.replace('\r\n', '\n').replace('\r', '\n')
        
        # Nếu chuỗi người dùng nhập khớp 100% với 4 mã mục tiêu
        if user_input == target_codes:
            try:
                # Giải mã để kiểm tra xem có lỗi không (dù không hiện ra)
                c.decode(user_input, False)
                
                # Lấy ngày hiện tại
                today = datetime.date.today()
                day = today.day
                
                # Tạo chuỗi kết quả
                result = f"Wait to evening 12/{day} + 2/2026"
            except Exception:
                # Nếu lỗi giải mã, im lặng không làm gì
                pass
                
    return render_template_string(PAGE, result=result)