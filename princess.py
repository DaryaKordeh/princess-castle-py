# شخصیت پرنسس (فقط با شکل‌های ساده کشیده شده)
import math

from settings import WIDTH

class Princess:
    def __init__(self, canvas):
        self.canvas = canvas
        self.x = 180
        self.y = 500
        self.speed = 0

    def move(self):
        self.x += self.speed
        self.x = max(50, min(WIDTH - 60, self.x))

    def wand_tip(self):
        return self.x + 48, self.y - 38

    def draw(self, frame):
        c = self.canvas
        c.delete("princess")
        x = self.x
        # هنگام راه رفتن کمی بالا و پایین می‌رود
        y = self.y + (math.sin(frame * 0.5) * 3 if self.speed else 0)
        t = "princess"

        # مو
        c.create_oval(x - 22, y - 62, x + 22, y - 5, fill="#763d22",
                      outline="", tags=t)
        # پیراهن
        c.create_polygon(x, y - 20, x - 38, y + 55, x + 38, y + 55,
                         fill="#ff69b4", outline="#e13f93", width=2, tags=t)
        for dx in (-22, 0, 22):
            c.create_oval(x + dx - 4, y + 40, x + dx + 4, y + 48,
                          fill="white", outline="", tags=t)
        # کفش
        c.create_oval(x - 16, y + 52, x - 4, y + 60, fill="#9b5de5",
                      outline="", tags=t)
        c.create_oval(x + 4, y + 52, x + 16, y + 60, fill="#9b5de5",
                      outline="", tags=t)
        # دست‌ها
        c.create_line(x - 8, y - 5, x - 28, y + 15, fill="#ffdbc4",
                      width=6, tags=t)
        c.create_line(x + 8, y - 5, x + 30, y - 12, fill="#ffdbc4",
                      width=6, tags=t)
        # صورت
        c.create_oval(x - 17, y - 55, x + 17, y - 21, fill="#ffdbc4",
                      outline="", tags=t)
        for dx in (-7, 7):
            c.create_oval(x + dx - 2, y - 41, x + dx + 2, y - 36,
                          fill="#3b2340", outline="", tags=t)
            c.create_oval(x + dx * 1.6 - 3, y - 34, x + dx * 1.6 + 3, y - 30,
                          fill="#ff9aa8", outline="", tags=t)
        c.create_arc(x - 6, y - 37, x + 6, y - 27, start=200, extent=140,
                     style="arc", outline="#c0392b", width=2, tags=t)
        # تاج
        c.create_polygon(x - 14, y - 53, x - 16, y - 70, x - 7, y - 61,
                         x, y - 74, x + 7, y - 61, x + 16, y - 70,
                         x + 14, y - 53, fill="#ffd700", outline="#d4a300",
                         tags=t)
        # عصای جادویی
        wx, wy = self.wand_tip()
        c.create_line(x + 28, y - 10, wx, wy, fill="white", width=3, tags=t)
        c.create_text(wx, wy, text="★", fill="#fff27a",
                      font=("Arial", 18), tags=t)
