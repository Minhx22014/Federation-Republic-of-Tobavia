import unicodedata

MORSE_CODE_DICT = {
    'A': '.-', 'B': '-...', 'C': '-.-.', 'D': '-..', 'E': '.', 'F': '..-.',
    'G': '--.', 'H': '....', 'I': '..', 'J': '.---', 'K': '-.-', 'L': '.-..',
    'M': '--', 'N': '-.', 'O': '---', 'P': '.--.', 'Q': '--.-', 'R': '.-.',
    'S': '...', 'T': '-', 'U': '..-', 'V': '...-', 'W': '.--', 'X': '-..-',
    'Y': '-.--', 'Z': '--..', '1': '.----', '2': '..---', '3': '...--',
    '4': '....-', '5': '.....', '6': '-....', '7': '--...', '8': '---..',
    '9': '----.', '0': '-----',
    '.': '.-.-.-', ',': '--..--', '?': '..--..', "'": '.----.', '!': '-.-.--',
    '/': '-..-.', '(': '-.--.', ')': '-.--.-', '&': '.-...', ':': '---...',
    ';': '-.-.-.', '=': '-...-', '+': '.-.-.', '-': '-....-', '_': '..--.-',
    '"': '.-..-.', '$': '...-..-', '@': '.--.-.',
    '[': '...-.-', ']': '-.-...', '{': '---.-', '}': '.---.',
    '%': '.....-', '*': '-..-..', '<': '..-..', '>': '.-.-..',
    '|': '-.-.-', '\\': '..--..-', '`': '.--..-',
}
REVERSE_MORSE = {v: k for k, v in MORSE_CODE_DICT.items()}

_VN = {
    'à': 'af', 'á': 'as', 'ả': 'ar', 'ã': 'ax', 'ạ': 'aj',
    'â': 'aa', 'ầ': 'aaf', 'ấ': 'aas', 'ẩ': 'aar', 'ẫ': 'aax', 'ậ': 'aaj',
    'ă': 'aw', 'ằ': 'awf', 'ắ': 'aws', 'ẳ': 'awr', 'ẵ': 'awx', 'ặ': 'awj',
    'đ': 'dd',
    'è': 'ef', 'é': 'es', 'ẻ': 'er', 'ẽ': 'ex', 'ẹ': 'ej',
    'ê': 'ee', 'ề': 'eef', 'ế': 'ees', 'ể': 'eer', 'ễ': 'eex', 'ệ': 'eej',
    'ì': 'if', 'í': 'is', 'ỉ': 'ir', 'ĩ': 'ix', 'ị': 'ij',
    'ò': 'of', 'ó': 'os', 'ỏ': 'or', 'õ': 'ox', 'ọ': 'oj',
    'ô': 'oo', 'ồ': 'oof', 'ố': 'oos', 'ổ': 'oor', 'ỗ': 'oox', 'ộ': 'ooj',
    'ơ': 'ow', 'ờ': 'owf', 'ớ': 'ows', 'ở': 'owr', 'ỡ': 'owx', 'ợ': 'owj',
    'ù': 'uf', 'ú': 'us', 'ủ': 'ur', 'ũ': 'ux', 'ụ': 'uj',
    'ư': 'uw', 'ừ': 'uwf', 'ứ': 'uws', 'ử': 'uwr', 'ữ': 'uwx', 'ự': 'uwj',
    'ỳ': 'yf', 'ý': 'ys', 'ỷ': 'yr', 'ỹ': 'yx', 'ỵ': 'yj',
}
VIETNAMESE_TELEX_MAP = dict(_VN)
for k, v in _VN.items():
    VIETNAMESE_TELEX_MAP[k.upper()] = v.upper()

REVERSE_TELEX_MAP = {}
for vn, tx in VIETNAMESE_TELEX_MAP.items():
    REVERSE_TELEX_MAP[tx] = vn
    if len(tx) > 1 and tx.islower() and vn.isupper():
        REVERSE_TELEX_MAP[tx.capitalize()] = vn
SORTED_TELEX_KEYS = sorted(REVERSE_TELEX_MAP, key=len, reverse=True)


def vietnamese_to_telex(text):
    text = unicodedata.normalize('NFC', text)
    return "".join(VIETNAMESE_TELEX_MAP.get(c, c) for c in text)


def telex_to_vietnamese(text):
    for key in SORTED_TELEX_KEYS:
        if key in text:
            text = text.replace(key, REVERSE_TELEX_MAP[key])
    return text


def char_to_rle_hex(morse):
    counts, cur, n = [], morse[0], 0
    for c in morse:
        if c == cur:
            n += 1
        else:
            counts.append(str(n))
            cur, n = c, 1
    counts.append(str(n))
    return f"{int(''.join(counts)):02X}"


def rle_hex_to_char(hex_code, prefix_char):
    upper = hex_code.endswith("(H)")
    if upper:
        hex_code = hex_code[:-3]
    try:
        rle = str(int(hex_code, 16))
    except ValueError:
        return "?"
    cur = "." if prefix_char == "D" else "-"
    other = "-" if cur == "." else "."
    morse = "".join((cur if i % 2 == 0 else other) * int(d) for i, d in enumerate(rle))
    ch = REVERSE_MORSE.get(morse, "?")
    return ch if upper else ch.lower()


def encode(text, use_telex=False):
    if use_telex:
        text = vietnamese_to_telex(text)
    out_lines = []
    for line in text.replace("\r\n", "\n").replace("\r", "\n").split("\n"):
        words = []
        for word in line.split(" "):
            prefixes, hexes = [], []
            for ch in word:
                m = MORSE_CODE_DICT.get(ch.upper())
                if m is None:
                    continue
                prefixes.append("D" if m[0] == "." else "H")
                h = char_to_rle_hex(m)
                hexes.append(h + "(H)" if ch.isupper() else h)
            if prefixes:
                words.append("".join(prefixes) + "-" + "-".join(hexes))
            else:
                words.append(word)
        out_lines.append(" ".join(words))
    return "\n".join(out_lines)


def decode(text, use_telex=False):
    out_lines = []
    for line in text.replace("\r\n", "\n").replace("\r", "\n").split("\n"):
        words = []
        for word in line.split(" "):
            parts = word.split("-")
            if len(parts) < 2:
                words.append(word)
                continue
            prefix, hexes = parts[0], parts[1:]
            words.append("".join(
                rle_hex_to_char(h, prefix[i]) for i, h in enumerate(hexes) if i < len(prefix)
            ))
        out_lines.append(" ".join(words))
    res = "\n".join(out_lines)
    return telex_to_vietnamese(res) if use_telex else res