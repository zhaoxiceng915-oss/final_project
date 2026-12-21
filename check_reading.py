def read_value(prompt):
    """讀取一個非負整數，輸入錯誤時讓使用者重新輸入。"""
    while True:
        try:
            value = int(input(prompt))
            if value >= 0:
                return value
        except ValueError:
            pass
        print("請輸入 0 或正整數。")


def calculate_difference(dry, wet):
    """回傳碰水讀值減去乾燥讀值的差。"""
    return wet - dry


if __name__ == "__main__":
    dry = read_value("請輸入乾燥時的讀值：")
    wet = read_value("請輸入碰水時的讀值：")
    print(f"讀值差（碰水－乾燥）：" {calculate_difference(dry, wet):.2f}")
