"""Đọc số tiền người dùng nhập ở ô "Số tiền chuyển" trên ví MoMo."""

DIGITS = "0123456789"


def digits_value(digits):
    """Giá trị số nguyên của chuỗi chỉ gồm chữ số, ví dụ "2024" thành 2024; chuỗi rỗng hoặc có ký tự khác chữ số trả về None."""

    if digits == "":
        return None

    def read_digits(end):
        # Trường hợp cơ sở
        if end == 0:
            return 0

        previous = read_digits(end - 1)

        if previous is None:
            return None

        digit = digits[end - 1]

        if digit not in DIGITS:
            return None

        # Phần ghép
        return previous * 10 + DIGITS.index(digit)

    return read_digits(len(digits))


def parse_amount(text):
    """Số tiền (số nguyên) từ chuỗi người dùng nhập, ví dụ " 1.234.567đ " thành 1234567; không hợp lệ trả về None."""

    text = text.strip()

    if text.endswith("đ"):
        text = text[:-1].strip()

    if text == "":
        return None

    if "." in text:
        groups = text.split(".")

        if len(groups[0]) < 1 or len(groups[0]) > 3:
            return None

        for group in groups:
            if group == "":
                return None

            for digit in group:
                if digit not in DIGITS:
                    return None

        for group in groups[1:]:
            if len(group) != 3:
                return None

        text = "".join(groups)

    else:
        for digit in text:
            if digit not in DIGITS:
                return None

    return digits_value(text)


def total_amounts(texts):
    """Bộ (tổng các số tiền hợp lệ, số dòng không hợp lệ) của list chuỗi texts."""

    def calculate(index):
        # Trường hợp cơ sở
        if index == len(texts):
            return 0, 0

        amount = parse_amount(texts[index])
        total, invalid = calculate(index + 1)

        # Phần ghép
        if amount is None:
            return total, invalid + 1

        return total + amount, invalid

    return calculate(0)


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
        "1.000.",
    ):
        print(repr(text), "->", parse_amount(text))
    print(
        "Tổng hóa đơn chia nhóm:",
        total_amounts(["120.000đ", "85.500", "abc", "1.000.000đ"]),
    )
