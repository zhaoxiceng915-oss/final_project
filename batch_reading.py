from check_reading import read_value

ALARM_THRESHOLD = 3000


def classify_reading(value, threshold):
    """依照感測讀值與門檻，回傳積水狀態。"""
    if value >= threshold:
        return "積水警報"
    return "正常"


def collect_readings(count, threshold):
    """逐筆讀取並判斷狀態，回傳整批紀錄。"""
    records = []
    for number in range(1, count + 1):
        value = read_value(f"請輸入第 {number} 筆感測讀值：")
        status = classify_reading(value, threshold)
        records.append({"序號": number, "讀值": value, "狀態": status})
        print(f"第 {number} 筆：{value}，{status}")
    return records


def count_alerts(records):
    """統計這批紀錄中出現積水警報的次數。"""
    total = 0
    for record in records:
        if record["狀態"] == "積水警報":
            total += 1
    return total


if __name__ == "__main__":
    history = collect_readings(3, ALARM_THRESHOLD)
    print(f"本次共 {len(history)} 筆，積水警報 {count_alerts(history)} 筆。")