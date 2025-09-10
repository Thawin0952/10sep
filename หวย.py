import requests
from bs4 import BeautifulSoup
import tkinter as tk
from tkinter import messagebox


def fetch_lottery_data():
    try:
        url = "https://www.lottery.co.th/small"
        response = requests.get(url)
        response.encoding = 'utf-8'
        soup = BeautifulSoup(response.text, "html.parser")

        
        result_section = soup.find("div", class_="content-box")
        if not result_section:
            return "ไม่พบข้อมูลในเว็บไซต์"

        
        results = result_section.get_text(separator="\n", strip=True)
        return results
    except Exception as e:
        return f"เกิดข้อผิดพลาด: {str(e)}"


def show_result():
    result = fetch_lottery_data()
    text_output.delete("1.0", tk.END)
    text_output.insert(tk.END, result)


window = tk.Tk()
window.title("แสดงผลรางวัลสลากกินแบ่งรัฐบาล")
window.geometry("600x400")


label = tk.Label(window, text="ผลรางวัลสลากกินแบ่ง (https://www.lottery.co.th/small)", font=("Tahoma", 14))
label.pack(pady=10)


text_output = tk.Text(window, wrap=tk.WORD, font=("Tahoma", 12))
text_output.pack(expand=True, fill=tk.BOTH, padx=10, pady=10)


refresh_btn = tk.Button(window, text="ดึงข้อมูลล่าสุด", command=show_result, bg="green", fg="white", font=("Tahoma", 12))
refresh_btn.pack(pady=10)


show_result()


window.mainloop()
