# ستاره‌ها، گلبرگ‌ها و جرقه‌های جادویی
import math
import random

from settings import WIDTH, HEIGHT, PETAL_COLORS, SPARK_COLORS


class Star:
    def __init__(self, canvas):
        self.canvas = canvas
        self.x = random.randint(0, WIDTH)
        self.y = random.randint(0, HEIGHT // 2)
        self.phase = random.uniform(0, 6.28)
        self.item = canvas.create_oval(0, 0, 0, 0, fill="white",
                                       outline="", tags="star")

    def update(self):
        # اندازه ستاره با سینوس کم و زیاد می‌شود (چشمک زدن)
        self.phase += 0.1
        r = 1.5 + math.sin(self.phase)
        self.canvas.coords(self.item, self.x - r, self.y - r,
                           self.x + r, self.y + r)


class Petal:
    def __init__(self, canvas):
        self.canvas = canvas
        self.item = canvas.create_oval(0, 0, 0, 0, outline="",
                                       fill=random.choice(PETAL_COLORS))
        self.reset()
        self.y = random.randint(0, HEIGHT)

    def reset(self):
        self.x = random.randint(0, WIDTH)
        self.y = -10
        self.speed = random.uniform(0.8, 2.2)
        self.swing = random.uniform(0, 6.28)

    def update(self):
        self.y += self.speed
        self.swing += 0.05
        self.x += math.sin(self.swing)
        if self.y > HEIGHT:
            self.reset()
        self.canvas.coords(self.item, self.x, self.y, self.x + 9, self.y + 6)
        self.canvas.tag_raise(self.item)


class Spark:
    def __init__(self, canvas, x, y, color=None):
        self.canvas = canvas
        self.x = x
        self.y = y
        angle = random.uniform(0, 6.28)
        power = random.uniform(1, 5)
        self.dx = math.cos(angle) * power
        self.dy = math.sin(angle) * power
        self.life = random.randint(18, 35)
        self.item = canvas.create_text(
            x, y, text=random.choice(["✦", "✧", "♥", "★"]),
            fill=color or random.choice(SPARK_COLORS),
            font=("Arial", random.randint(9, 17)))

    def update(self):
        self.x += self.dx
        self.y += self.dy
        self.dy += 0.12  # جاذبه
        self.life -= 1
        self.canvas.coords(self.item, self.x, self.y)

    def is_dead(self):
        return self.life <= 0
