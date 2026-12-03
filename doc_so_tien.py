
"""Đọc số tiền người dùng nhập ở ô "Số tiền chuyển" trên ví MoMo."""

DIGITS = "0123456789"


def digits_value(digits):
    """Đổi chuỗi chữ số thành số nguyên bằng đệ quy, O(d)."""

    if digits == "":
        return None

    def read_number(position):
        if position == 0:
            if digits[position] not in DIGITS:
                return None
            return DIGITS.index(digits[position])

        current_char = digits[position]

        if current_char not in DIGITS:
            return None

        smaller_value = read_number(position - 1)

        if smaller_value is None:
            return None

        return smaller_value * 10 + DIGITS.index(current_char)

    return read_number(len(digits) - 1)


def parse_amount(text):
    """Kiểm tra định dạng và đọc số tiền, O(d)."""

    text = text.strip()

    if text.endswith("đ"):
        text = text[:-1].strip()

    if text == "":
        return None

    groups = text.split(".")

    # Nếu có dấu chấm, nhóm đầu phải có từ 1 đến 3 chữ số
    if len(groups) > 1:
        if len(groups[0]) < 1 or len(groups[0]) > 3:
            return None

    # Kiểm tra các nhóm không được rỗng và chỉ chứa chữ số
    for group in groups:
        if group == "":
            return None

        for char in group:
            if char not in DIGITS:
                return None

    # Các nhóm phía sau phải có đúng 3 chữ số
    for position in range(1, len(groups)):
        if len(groups[position]) != 3:
            return None

    digits = "".join(groups)

    return digits_value(digits)


def total_amounts(texts):
    """Tính tổng và đếm dòng sai bằng đệ quy, O(n*d)."""

    def calculate(position, total, errors):
        if position == len(texts):
            return (total, errors)

        amount = parse_amount(texts[position])

        if amount is None:
            return calculate(position + 1, total, errors + 1)

        return calculate(position + 1, total + amount, errors)

    return calculate(0, 0, 0)


if __name__ == "__main__":
    for text in (
        "50000",
        "1.234.567đ",
        " 20.000 đ ",
        "0",
        "1.23.456",
        "12a",
        "",
        ".500",
        "1.000."
    ):
        print(repr(text), "->", parse_amount(text))

    print(
        "Tổng hóa đơn chia nhóm:",
        total_amounts([
            "120.000đ",
            "85.500",
            "abc",
            "1.000.000đ"
        ])
    )