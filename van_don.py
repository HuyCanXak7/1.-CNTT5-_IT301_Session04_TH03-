
"""Nghiệp vụ kiểm tra mã vận đơn tại bưu cục J&T Express."""

SAMPLE_PARCELS = [
    ["JT8402193752", "Nguyễn Hoài An"],
    ["JT5120064380", "Trần Bảo Ngọc"],
    ["JT7301182643", "Lê Quốc Huy"]
]


def make_parcels():
    """Có sẵn. Trả về bản sao danh sách đơn đã nhận."""
    return [p[:] for p in SAMPLE_PARCELS]


def clean(text):
    """Bỏ dấu cách, dấu gạch ngang và chuyển chữ hoa bằng đệ quy."""
    if text == "":
        return ""
    char = text[0]
    if char == " " or char == "-":
        return clean(text[1:])
    return char.upper() + clean(text[1:])


def luhn_sum(digits, double):
    """Tính tổng Luhn từ phải sang trái bằng đệ quy."""
    if digits == "":
        return 0

    digit = int(digits[-1])

    if double:
        digit *= 2
        if digit > 9:
            digit -= 9

    return digit + luhn_sum(digits[:-1], not double)


def check_digit(body):
    """Tính chữ số kiểm tra cho 9 chữ số đầu."""
    if len(body) != 9 or not body.isascii() or not body.isdigit():
        raise ValueError("Cần đúng 9 chữ số")

    total = luhn_sum(body, True)
    return str((10 - total % 10) % 10)


def normalize(text):
    """Làm sạch và kiểm tra định dạng mã vận đơn."""
    code = clean(text)

    if len(code) != 12:
        raise ValueError("Mã vận đơn phải gồm JT và 10 chữ số")

    if not code.startswith("JT"):
        raise ValueError("Mã vận đơn phải gồm JT và 10 chữ số")

    digits = code[2:]
    if not digits.isascii() or not digits.isdigit():
        raise ValueError("Mã vận đơn phải gồm JT và 10 chữ số")

    return code


def is_valid(code):
    """Kiểm tra chữ số kiểm tra của mã đã đúng định dạng."""
    return luhn_sum(code[2:], False) % 10 == 0


def invalid_codes(codes):
    """Lọc mã sai bằng đệ quy, giữ nguyên thứ tự."""
    if codes == []:
        return []

    original = codes[0].strip()
    invalid = False

    try:
        code = normalize(original)
        invalid = not is_valid(code)
    except ValueError:
        invalid = True

    if invalid:
        return [original] + invalid_codes(codes[1:])

    return invalid_codes(codes[1:])


def receive(parcels, code_text, name):
    """Kiểm tra và nhận đơn mới."""
    code = normalize(code_text)

    if not is_valid(code):
        raise ValueError("Mã vận đơn sai chữ số kiểm tra")

    for parcel in parcels:
        if parcel[0] == code:
            raise ValueError(f"Mã {code} đã được nhận")

    receiver = name.strip()
    if receiver == "":
        raise ValueError("Người nhận không được để trống")

    parcel = [code, receiver]
    parcels.append(parcel)
    return parcel
