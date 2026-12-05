from flask import Blueprint, render_template_string, request, session, redirect, url_for
import datetime
import cipher_v1 as c

SECRET_PATH = "/ytet" 
bp = Blueprint("secret_gate", __name__)

PAGE = """<!doctype html>
<html lang="vi">
<head>
    <meta charset="utf-8">
    <meta name="robots" content="noindex,nofollow">
    <title>Restricted</title>
    <style>
        body{font-family:monospace;background:#111;color:#ddd;max-width:600px;margin:2rem auto;padding:0 1rem;}
        textarea{width:100%;background:#1b1b1b;color:#ddd;border:1px solid #444;padding:.5rem;box-sizing:border-box;margin-bottom:10px; font-family:monospace; font-size: 14px; resize: none;}
        textarea:focus { outline: none; border-color: #666; }
        button{background:#222;color:#ddd;border:1px solid #555;padding:.4rem 1.5rem;margin-top:.5rem;cursor:pointer; font-family:monospace;}
        button:hover { background: #333; }
        .result { font-style: italic; font-size: 12px; color: #888; margin-top: 1rem; }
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
    <div class="result">{{ result }}</div>
    {% endif %}
</body>
</html>"""

@bp.route(SECRET_PATH, methods=["GET", "POST"])
def secret_page():
    # Lấy kết quả từ session (nếu có), sau đó xóa ngay lập tức để F5 không bị lặp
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
            today = datetime.date.today()
            final_day = today.day + 2
            # Lưu kết quả vào session
            session['wait_result'] = f"Wait to evening 12/{final_day}/2026"
            # Chuyển hướng (Redirect) để tránh lỗi F5 gửi lại form
            return redirect(SECRET_PATH)
            
    return render_template_string(PAGE, result=result)