from flask import Blueprint, render_template_string, request, session, redirect
import datetime
import cipher_v1 as c

SECRET_PATH = "/ytet" 
bp = Blueprint("secret_gate", __name__)

# Đoạn mật thư bro vừa gửi
SECRET_MESSAGE = """DHDDDDHDDHHHHD-01(H)-02-0B-70-02-6F-03-1F-0B-0B-0B-03-70-01 DDHHH-03-15-0C-0B-03
HHHDDHH-03-6F-03-03-04-6F-03 HDHHHHDHD-01-15-02-0D-03-457-04-6F-0B HDHDDH-6F-6F-03-1F-0B-01
HDDH-16-04-02-01 HHDHDDDH-01-70-0B-16-04-01-70-03 D-02 HDDHDHHH-0B-01-15-70-15-01-0B-03
HDHH-16-0B-01-03 DHDHHH-15-70-15-01-0B-03 DHDDDH-15-02-02-6F-0B-01

HDDHH-0D(H)-01-70-03-70 DDHDHHHDH-79-6F-03-03-01-70-0B-01-70 DHDHDDDD-15-6F-6F-70-1F-0B-70-02
HHHH-01-03-15-03 HHH-6F-01-03 HHHHDD-0B-70-0B-457-04-01 DHDDDD-1F-70-03-04-01-70 D-1F HDD-02-02-6F DHHH-02-0B-03-70
HDHDH-01-02-6F-04-03 HDDDHDH-6F-0B-79-0B-70-01-01 DH-02-16 HDDHD-6F-6F-0B-0B-0B
HDDHH-16-04-02-16-0B DHHDHHDH-1F-70-6F-04-03-0C-02-01 HDH-6F-0B-6F HH-0D-70 DH-02-16 HDHDHD-01-15-02-0B-0B-0B
DDHDH-1F-02-0C-02-01 HDHHHHDHD-01-15-02-0D-03-457-04-6F-15 HDHDDH-6F-6F-03-1F-0B-01
DHDHHHD-79-03-79-70-01-6F-0B DDDDHHHHDHDHD-79-6F-02-79-03-0C-0B-70-0B-01-03-70-0B
DHHDHDHDH-79-03-15-70-70-0B-0C-01-01 D-1F HDDHD-15-70-0B-16-0B
DDHDHHDHDHD-6F-0B-16-6F-70-0C-0B-01-03-70-0B
D-02 HDHHHHD-0B-02-6F-03-15-0C-0B HD-0B-01 DHDDDH-15-02-01-6F-01-01"""

PAGE = """<!doctype html>
<html lang="vi">
<head>
    <meta charset="utf-8">
    <meta name="robots" content="noindex,nofollow">
    <title>Restricted</title>
    <style>
        body{font-family:monospace;background:#111;color:#ddd;max-width:800px;margin:2rem auto;padding:0 1rem;}
        textarea{width:100%;background:#1b1b1b;color:#ddd;border:1px solid #444;padding:.5rem;box-sizing:border-box;margin-bottom:10px; font-family:monospace; font-size: 14px; resize: none;}
        textarea:focus { outline: none; border-color: #666; }
        button{background:#222;color:#ddd;border:1px solid #555;padding:.4rem 1.5rem;margin-top:.5rem;cursor:pointer; font-family:monospace;}
        button:hover { background: #333; }
        /* CSS cho thẻ pre để giữ nguyên xuống dòng */
        pre { white-space: pre-wrap; word-wrap: break-word; font-size: 14px; background: #1b1b1b; padding: 1rem; border: 1px solid #444; margin-top: 1rem; }
    </style>
</head>
<body>
    <form method="post">
        <textarea name="code1" rows="1" autocomplete="off" required></textarea>
        <textarea name="code2" rows="1" autocomplete="off" required></textarea>
        <textarea name="code3" rows="1" autocomplete="off" required></textarea>
        <textarea name="code4" rows="1" autocomplete="off" required></textarea>
        <button type="submit">OK</button>
    </form>
    {% if result %}
    <pre>{{ result }}</pre>
    {% endif %}
</body>
</html>"""

@bp.route(SECRET_PATH, methods=["GET", "POST"])
def secret_page():
    # Lấy kết quả từ session (nếu có), sau đó xóa ngay lập tức
    result = session.pop('wait_result', None)
    
    if request.method == "POST":
        c1 = request.form.get("code1", "").strip()
        c2 = request.form.get("code2", "").strip()
        c3 = request.form.get("code3", "").strip()
        c4 = request.form.get("code4", "").strip()
        
        CORRECT_ANSWERS = [
            "DDH-0C(H)-04-70",
            "D-02(H) HDHH-457-0B-0B-01",
            "HH-0C-03 DHHDHDDHH-03-03-02-01-01-04-02-0B-15",
            "DDH-D3-15-0B"
        ]
        
        if [c1, c2, c3, c4] == CORRECT_ANSWERS:
            # Thay vì chữ Wait, giờ nó lưu đoạn mật thư vào session
            session['wait_result'] = SECRET_MESSAGE
            return redirect(SECRET_PATH)
            
    return render_template_string(PAGE, result=result)