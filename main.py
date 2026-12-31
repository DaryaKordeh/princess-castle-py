# قلعه جادویی پرنسس 👑
import random
import tkinter as tk

from effects import Petal, Spark, Star
from princess import Princess
from scene import draw_castle, draw_flags, draw_moon_or_sun, draw_sky
from settings import DAY, DELAY, HEIGHT, NIGHT, SPARK_COLORS, WIDTH


class App:
    def __init__(self, root):
        self.root = root
        self.canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT,
                                highlightthickness=0)
        self.canvas.pack()
        self.is_night = True
        self.frame = 0
        self.sparks = []
        self.build_world()

        self.canvas.bind("<Button-1>", self.on_click)
        self.canvas.bind("<Motion>", self.on_mouse_move)
        root.bind("<KeyPress-Left>", lambda e: self.set_speed(-6))
        root.bind("<KeyPress-Right>", lambda e: self.set_speed(6))
        root.bind("<KeyRelease-Left>", lambda e: self.set_speed(0))
        root.bind("<KeyRelease-Right>", lambda e: self.set_speed(0))
        root.bind("<space>", self.fireworks)
        root.bind("n", self.toggle_night)

        self.animate()

    def build_world(self):
        """کل صحنه را از اول می‌سازد (موقع تغییر روز و شب)"""
        self.canvas.delete("all")
        self.sparks = []
        theme = NIGHT if self.is_night else DAY

        draw_sky(self.canvas, theme)
        self.stars = []
        if self.is_night:
            self.stars = [Star(self.canvas) for _ in range(70)]
        draw_moon_or_sun(self.canvas, self.is_night)
        draw_castle(self.canvas, theme)
        self.princess = getattr(self, "princess", None) or Princess(self.canvas)
        self.petals = [Petal(self.canvas) for _ in range(35)]

        self.canvas.create_text(
            WIDTH / 2, HEIGHT - 18, fill="white", font=("Arial", 11, "bold"),
            text="← → : walk    SPACE : fireworks    N : day/night    "
                 "Click : magic", tags="help")

    def set_speed(self, speed):
        self.princess.speed = speed

    def add_sparks(self, x, y, count, color=None):
        for _ in range(count):
            self.sparks.append(Spark(self.canvas, x, y, color))

    def on_click(self, event):
        self.add_sparks(event.x, event.y, 30)

    def on_mouse_move(self, event):
        self.add_sparks(event.x, event.y, 1)

    def fireworks(self, event=None):
        for _ in range(4):
            x = random.randint(100, WIDTH - 100)
            y = random.randint(60, 250)
            self.add_sparks(x, y, 35, random.choice(SPARK_COLORS))

    def toggle_night(self, event=None):
        self.is_night = not self.is_night
        self.build_world()

    def animate(self):
        self.frame += 1
        for star in self.stars:
            star.update()
        draw_flags(self.canvas, self.frame)
        self.princess.move()
        self.princess.draw(self.frame)
        for petal in self.petals:
            petal.update()

        # جرقه ریز از نوک عصا
        if self.frame % 4 == 0:
            self.add_sparks(*self.princess.wand_tip(), 1)

        for spark in self.sparks:
            spark.update()
            self.canvas.tag_raise(spark.item)
            if spark.is_dead():
                self.canvas.delete(spark.item)
        self.sparks = [s for s in self.sparks if not s.is_dead()]

        self.root.after(DELAY, self.animate)


if __name__ == "__main__":
    window = tk.Tk()
    window.title("Princess Magic Castle 👑")
    window.resizable(False, False)
    App(window)
    window.mainloop()
