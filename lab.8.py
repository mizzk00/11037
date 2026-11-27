import tkinter as tk
from tkinter import messagebox
import math

class PlotApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Лабораторная работа №8 - Вариант 4")
        self.root.geometry(f"{int(root.winfo_screenwidth()*0.9)}x{int(root.winfo_screenheight()*0.9)}")

        self.canvas_width = int(root.winfo_screenwidth() * 0.85)
        self.canvas_height = int(root.winfo_screenheight() * 0.7)
        
        self.canvas = tk.Canvas(root, width=self.canvas_width, height=self.canvas_height, bg="white")
        self.canvas.grid(row=0, column=0, columnspan=10, padx=10, pady=10)
        
        tk.Label(root, text="Xmin:", font=("Arial", 12)).grid(row=1, column=0, sticky="e")
        self.ent_xmin = tk.Entry(root, width=8, font=("Arial", 12))
        self.ent_xmin.insert(0, "1.5")
        self.ent_xmin.grid(row=1, column=1, padx=5, pady=5)
        
        tk.Label(root, text="Xmax:", font=("Arial", 12)).grid(row=1, column=2, sticky="e")
        self.ent_xmax = tk.Entry(root, width=8, font=("Arial", 12))
        self.ent_xmax.insert(0, "10")
        self.ent_xmax.grid(row=1, column=3, padx=5, pady=5)
        
        tk.Label(root, text="Dx:", font=("Arial", 12)).grid(row=1, column=4, sticky="e")
        self.ent_dx = tk.Entry(root, width=8, font=("Arial", 12))
        self.ent_dx.insert(0, "0.1")
        self.ent_dx.grid(row=1, column=5, padx=5, pady=5)
        
        tk.Label(root, text="Точность Eps:", font=("Arial", 12)).grid(row=1, column=6, sticky="e")
        self.ent_eps = tk.Entry(root, width=8, font=("Arial", 12))
        self.ent_eps.insert(0, "0.001")
        self.ent_eps.grid(row=1, column=7, padx=5, pady=5)
        
        tk.Label(root, text="Параметр b:", font=("Arial", 12)).grid(row=2, column=0, sticky="e")
        self.ent_b = tk.Entry(root, width=8, font=("Arial", 12))
        self.ent_b.insert(0, "2.0")
        self.ent_b.grid(row=2, column=1, padx=5, pady=5)
        
        self.btn_draw = tk.Button(root, text="Рисовать", font=("Arial", 12), bg="lightgreen", command=self.draw_graphs)
        self.btn_draw.grid(row=2, column=4, columnspan=2, padx=10, pady=10, sticky="we")
        
        self.btn_exit = tk.Button(root, text="Выход", font=("Arial", 12), bg="lightcoral", command=root.quit)
        self.btn_exit.grid(row=2, column=6, columnspan=2, padx=10, pady=10, sticky="we")

    def calc_y(self, x, eps):
        """Вычисление первой функции через ряд Тейлора (Вариант 4)"""
        if abs(x) <= 1.0:
            return None
        
        an = -1.0 / x
        y = math.pi / 2.0 + an
        n = 0
        
        while True:
            k = - (2 * n + 1) / ((2 * n + 3) * (x ** 2))
            an = an * k
            y += an
            n += 1
            if abs(an) < eps:
                break
        return y

    def calc_z(self, x, b):
        """Вычисление второй функции"""
        return math.atan(x) + b

    def draw_graphs(self):
        """Основная функция отрисовки графиков"""
        self.canvas.delete("all")
        
        try:
            xmin = float(self.ent_xmin.get())
            xmax = float(self.ent_xmax.get())
            dx = float(self.ent_dx.get())
            eps = float(self.ent_eps.get())
            b = float(self.ent_b.get())
        except ValueError:
            messagebox.showerror("Ошибка ввода", "Пожалуйста, введите корректные числовые значения.")
            return

        if dx <= 0 or eps <= 0 or xmin >= xmax:
            messagebox.showerror("Ошибка", "Проверьте пределы (Xmin < Xmax) и шаги (Dx, Eps > 0).")
            return
        
        if xmin > -1 and xmax < 1:
            messagebox.showwarning("Внимание", "Функция y(x) не определена на интервале (-1; 1).\nВведите Xmin > 1 или Xmax < -1.")
            return

        x_vals = []
        y_vals = []
        z_vals = []
        
        step = (xmax - xmin) / 500.0 
        x = xmin
        while x <= xmax + step/2:
            x_vals.append(x)
            y_vals.append(self.calc_y(x, eps))
            z_vals.append(self.calc_z(x, b))
            x += step

        valid_y = [y for y in y_vals if y is not None]
        all_y = valid_y + z_vals
        
        if not all_y:
            return
            
        ymin = min(all_y)
        ymax = max(all_y)
        

        y_padding = (ymax - ymin) * 0.1 if ymax != ymin else 1.0
        ymin -= y_padding
        ymax += y_padding

        margin_x = 50
        margin_y = 50
        cw = self.canvas_width - 2 * margin_x
        ch = self.canvas_height - 2 * margin_y

        kx = cw / (xmax - xmin)
        ky = ch / (ymax - ymin)

        def to_screen(x_val, y_val):
            px = margin_x + (x_val - xmin) * kx
            py = self.canvas_height - margin_y - (y_val - ymin) * ky
            return px, py

        if ymin <= 0 <= ymax:
            px0, py0 = to_screen(xmin, 0)
            px1, py1 = to_screen(xmax, 0)
            self.canvas.create_line(px0, py0, px1, py1, fill="black", width=2)
            self.canvas.create_text(px1+15, py1, text="X", font=("Arial", 14, "bold"))
            
        if xmin <= 0 <= xmax:
            px0, py0 = to_screen(0, ymin)
            px1, py1 = to_screen(0, ymax)
            self.canvas.create_line(px0, py0, px1, py1, fill="black", width=2)
            self.canvas.create_text(px1, py1-15, text="Y", font=("Arial", 14, "bold"))
            
        pen_down = False
        for i in range(len(x_vals)):
            if y_vals[i] is not None:
                px, py = to_screen(x_vals[i], y_vals[i])
                if not pen_down:
                    last_px, last_py = px, py
                    pen_down = True
                else:
                    self.canvas.create_line(last_px, last_py, px, py, fill="blue", width=2)
                    last_px, last_py = px, py
            else:
                pen_down = False

        for i in range(len(x_vals) - 1):
            px1, py1 = to_screen(x_vals[i], z_vals[i])
            px2, py2 = to_screen(x_vals[i+1], z_vals[i+1])
            self.canvas.create_line(px1, py1, px2, py2, fill="red", width=2)

        self.canvas.create_text(self.canvas_width//2, 20, 
                                text="Графики функций y(x) и z(x)", 
                                font=("Arial", 16, "bold"))
        
        self.canvas.create_rectangle(20, 40, 40, 50, fill="blue", outline="blue")
        self.canvas.create_text(50, 45, text="y(x) - Ряд Тейлора", anchor="w", font=("Arial", 12))
        
        self.canvas.create_rectangle(20, 60, 40, 70, fill="red", outline="red")
        self.canvas.create_text(50, 65, text=f"z(x) = arctg(x) + {b}", anchor="w", font=("Arial", 12))

if __name__ == "__main__":
    root = tk.Tk()
    app = PlotApp(root)
    root.mainloop()
