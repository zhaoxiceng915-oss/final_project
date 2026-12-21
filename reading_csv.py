import csv
from pathlib import Path

CSV_FILE = Path(__file__).with_name("readings.csv")
THRESHOLD = 3000
fields = ["讀值", "狀態"]

try:
    while True:
        text = input("請輸入水位讀值，或輸入 q 結束：").strip()
        if text.lower() == "q":
            break

        try:
            value = int(text)
            if value < 0:
                raise ValueError
        except ValueError:
            print("請輸入 0 或正整數，例如 6000。")
            continue

        status = "警報" if value >= THRESHOLD else "正常"
        new_file = not CSV_FILE.exists() or CSV_FILE.stat().st_size == 0

        with CSV_FILE.open("a", newline="", encoding="utf-8-sig") as file:
            writer = csv.DictWriter(file, fieldnames=fields)
            if new_file:
                writer.writeheader()
            writer.writerow({"讀值": value, "狀態": status})

        print(f"已儲存：{value}，{status}")

    if CSV_FILE.exists():
        with CSV_FILE.open("r", newline="", encoding="utf-8-sig") as file:
            records = list(csv.DictReader(file))

        alarms = sum(row["狀態"] == "警報" for row in records)
        print(f"CSV 累計 {len(records)} 筆，其中 {alarms} 筆警報。")
    else:
        print("目前還沒有感測紀錄。")

except OSError as error:
    print(f"無法讀寫 CSV 檔案：{error}")