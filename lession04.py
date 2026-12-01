SUPPORTED = ["O(1)", "O(log n)", "O(n)", "O(n log n)", "O(n^2)"]
def halvings(n):
    """Đếm số lần chia đôi n cho đến khi giảm xuống còn 1 (với n >= 1)."""
    count = 0
    current = n
    while current > 1:
        current //= 2
        count += 1
    return count
def normalize(complexity):
    """Chuẩn hóa chuỗi độ phức tạp về một dạng trong SUPPORTED, hoặc None."""
    if not isinstance(complexity, str):
        return None
    compact = "".join(complexity.split())
    if not compact:
        return None
    if compact[0] in ("o", "O"):
        compact = "O" + compact[1:]
    compact = compact.replace("N", "n").replace("²", "^2")
    if compact == "O(nlogn)":
        compact = "O(n log n)"
    if compact in SUPPORTED:
        return compact
    return None
def estimate_steps(complexity, n):
    """Ước lượng số bước (ít nhất là 1); trả về None nếu không hỗ trợ hoặc n <= 0."""
    if not isinstance(n, int) or isinstance(n, bool) or n <= 0:
        return None
    canon = normalize(complexity)
    if canon is None:
        return None
    if canon == "O(1)":
        steps = 1
    elif canon == "O(log n)":
        steps = halvings(n)
    elif canon == "O(n)":
        steps = n
    elif canon == "O(n log n)":
        steps = n * halvings(n)
    else:  # "O(n^2)"
        steps = n * n
    return max(1, steps)
def growth_ratio(complexity, n1, n2):
    """Tính tỉ lệ số bước khi đổi từ n1 sang n2, làm tròn 1 chữ số thập phân."""
    steps1 = estimate_steps(complexity, n1)
    steps2 = estimate_steps(complexity, n2)
    if steps1 is None or steps2 is None or steps1 == 0:
        return None
    return round(steps2 / steps1, 1)
def fits_window(complexity, n, steps_per_second, seconds):
    """Kiểm tra báo cáo có chạy kịp trong khung giờ cho phép hay không."""
    trimmed = complexity.strip() if isinstance(complexity, str) else ""
    if normalize(complexity) is None:
        return f"Không hỗ trợ độ phức tạp {trimmed}."

    if not isinstance(n, int) or isinstance(n, bool) or n <= 0:
        return "Số lượng dữ liệu phải lớn hơn 0."
    steps = estimate_steps(complexity, n)
    allowed_steps = steps_per_second * seconds
    if steps <= allowed_steps:
        return f"Kịp: cần khoảng {steps} bước, khung giờ cho phép {allowed_steps} bước."
    over_steps = steps - allowed_steps
    return f"Không kịp: cần khoảng {steps} bước, vượt {over_steps} bước."
if __name__ == "__main__":
    print(f"O(1)       n = 1.000.000: {estimate_steps('O(1)', 1_000_000)}")
    print(f"O(log n)   n = 1.000.000: {estimate_steps('O(log n)', 1_000_000)}")
    print(f"O(n)       n = 1.000.000: {estimate_steps('O(n)', 1_000_000)}")
    print(f"O(n log n) n = 1.000.000: {estimate_steps('O(n log n)', 1_000_000)}")
    print(f"O(n^2)     n = 1.000.000: {estimate_steps('O(n^2)', 1_000_000)}")
    print(f"Tăng khi n từ 1.000 lên 10.000, O(n^2): {growth_ratio('O(n^2)', 1_000, 10_000)}")
    print(f"Tăng khi n từ 1.000 lên 10.000, O(log n): {growth_ratio('O(log n)', 1_000, 10_000)}")
    print(f"O(n log n) với n = 1: {estimate_steps('O(n log n)', 1)}")
    print(fits_window("O(n log n)", 2_000_000, 1_000_000, 7200))
    print(fits_window("O(n^2)", 2_000_000, 1_000_000, 72))
    print(fits_window("O(2^n)", 100, 1_000_000, 7200))
    print(fits_window("O(n)", 0, 1_000_000, 7200))
