from flask import Blueprint, render_template_string, request
import cipher_v1 as c

# Đổi đường dẫn bí mật ở đây. Không có link nào trỏ tới, không nằm trong ALLOWED_FILES.
SECRET_PATH = "/tshhst"

bp = Blueprint("hidden_cipher", __name__)

PAGE = """<!doctype html>
<html lang="vi"><head><meta charset="utf-8">
<meta name="robots" content="noindex,nofollow">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Archive</title>
<style>
body{font-family:monospace;background:#111;color:#ddd;max-width:720px;margin:2rem auto;padding:0 1rem}
textarea{width:100%;height:9rem;background:#1b1b1b;color:#ddd;border:1px solid #444;padding:.5rem;box-sizing:border-box}
select,button{background:#222;color:#ddd;border:1px solid #555;padding:.4rem .8rem;margin:.5rem .5rem .5rem 0}
pre{white-space:pre-wrap;word-break:break-all;background:#1b1b1b;border:1px solid #444;padding:.5rem;min-height:3rem}
.err{color:#e66}
</style></head><body>
<form method="post">
<select name="mode"><option value="encode" {{ 'selected' if mode=='encode' }}>Encode</option>
<option value="decode" {{ 'selected' if mode=='decode' }}>Decode</option></select>
<label><input type="checkbox" name="telex" {{ 'checked' if telex }}> Telex</label>
<textarea name="text" placeholder="...">{{ text }}</textarea>
<button type="submit">Process</button>
</form>
{% if error %}<p class="err">{{ error }}</p>{% endif %}
{% if result is not none %}<pre>{{ result }}</pre>{% endif %}
</body></html>"""


@bp.route(SECRET_PATH, methods=["GET", "POST"])
def cipher_page():
    mode = request.form.get("mode", "encode")
    text = request.form.get("text", "")
    telex = "telex" in request.form
    result = error = None
    if request.method == "POST" and text.strip():
        try:
            fn = c.encode if mode == "encode" else c.decode
            result = fn(text[:5000], telex)
        except Exception as e:
            error = str(e)
    return render_template_string(PAGE, mode=mode, text=text, telex=telex, result=result, error=error)