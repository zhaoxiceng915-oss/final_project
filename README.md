# final_project

## 作品說明
本作品使用 ESP32 讀取感測器數值，偵測感測區是否碰水，並在碰水時透過蜂鳴器發出警報。

## 測試方式與結果
1. 在 Thonny 執行 ，觀察下方 Shell 顯示的感測器讀值。
2. 讓感測區碰水，這次測試觀察到讀值升到 6000 多，蜂鳴器發出警報。
3. 擦乾感測區後，觀察到讀值回到 0。

以上數字是感測器的原始讀值，單位並非濕度百分比。
def read_value(prompt):
    """讀取一個非負整數，輸入錯誤時讓使用者重新輸入。"""
    while True:
        try:
            value = int(input(prompt))
            if value >= 0:
                return value
        except ValueError:
            pass
        print("請輸入 0 或正整數，例如 0 或 6000。")


def calculate_difference(dry, wet):
    """回傳碰水讀值減去乾燥讀值的差。"""
    return wet - dry


if __name__ == "__main__":
    dry = read_value("請輸入乾燥時的讀值：")
    wet = read_value("請輸入碰水時的讀值：")
    print("讀值差（碰水－乾燥）：", calculate_difference(dry, wet))
