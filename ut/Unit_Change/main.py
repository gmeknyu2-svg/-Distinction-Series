import tkinter as tk
from fractions import Fraction
import math

def calc():
    val = int(ent.get())
    frac = Fraction(val, 180)
    rad = math.radians(val)         # 실제 라디안 소수점 값 계산
    
    res.config(text=f"{frac}π")     # 윗줄: 분수 형태 (예: 1/2π)
    res2.config(text=f"{rad} rad")  # 아랫줄: 소수점 라디안 (예: 1.5707963267948966 rad)

win = tk.Tk()
win.title("단위 변환기")
win.geometry("800x800")             # 라벨 하나 늘어나서 세로 길이 살짝 키움

ent = tk.Entry(win)
ent.pack()

btn = tk.Button(win, text="변환", command=calc)
btn.pack()



res = tk.Label(win, text="분수 결과 대기중")
res.pack()

res2 = tk.Label(win, text="rad 결과 대기중")
res2.pack()

a = tk.Label(win, text="주의사항 소수점은 변환이 불가능하며 아래가 라디안 위에 각도입니다   Note: Decimals cannot be converted, and below are the angles in radians.")
a.pack()

win.mainloop()