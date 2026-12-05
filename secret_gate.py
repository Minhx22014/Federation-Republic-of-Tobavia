from flask import Blueprint, render_template_string, request
import datetime
import cipher_v1 as c

SECRET_PATH = "/ytet" 
bp = Blueprint("secret_gate", __name__)

# Giao diện: 4 ô input, nút OK, không có placeholder
PAGE = """<!doctype html>
<html lang="vi">
<head>
    <meta charset="utf-8">
    <meta name="robots" content="noindex,nofollow">
    <title>Restricted</title>
    <style>
        body{font-family:monospace;background:#111;color:#ddd;max-width:600px;margin:2rem auto;padding:0 1rem;}
        /* Dùng textarea để nhập được dấu cách */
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
    result = None
    if request.method == "POST":
        c1 = request.form.get("code1", "").strip()
        c2 = request.form.get("code2", "").strip()
        c3 = request.form.get("code3", "").strip()
        c4 = request.form.get("code4", "").strip()
        
        # 4 đáp án là 4 mã gốc của bro
        CORRECT_ANSWERS = [
            "DDH-0C(H)-04-70",
            "D-02(H) HDHH-457-0B-0B-01",
            "HH-0C-03 DHHDHDDHH-03-03-02-01-01-04-02-0B-15",
            "DDH-D3-15-0B"
        ]
        
        # So sánh
        if [c1, c2, c3, c4] == CORRECT_ANSWERS:
            today = datetime.date.today()
            final_day = today.day + 2
            result = f"Wait to evening 12/{final_day}/2026"
                
    return render_template_string(PAGE, result=result)