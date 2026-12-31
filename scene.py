# کشیدن آسمان، ماه یا خورشید و قلعه
import math

from settings import WIDTH, HEIGHT


def mix_color(c1, c2, t):
    """ترکیب دو رنگ برای ساختن آسمان طیفی (t بین ۰ و ۱)"""
    result = "#"
    for i in (1, 3, 5):
        a = int(c1[i:i + 2], 16)
        b = int(c2[i:i + 2], 16)
        result += f"{int(a + (b - a) * t):02x}"
    return result


def draw_sky(canvas, theme):
    step = 6
    for y in range(0, HEIGHT, step):
        color = mix_color(theme["top"], theme["bottom"], y / HEIGHT)
        canvas.create_rectangle(0, y, WIDTH, y + step, fill=color,
                                outline="", tags="background")


def draw_moon_or_sun(canvas, is_night):
    color = "#fff6c9" if is_night else "#ffd93b"
    canvas.create_oval(730, 60, 810, 140, fill=color, outline="",
                       tags="scenery")
    if is_night:
        # یک دایره هم‌رنگ آسمان تا ماه هلالی شود
        canvas.create_oval(710, 50, 785, 125, fill="#2d1757", outline="",
                           tags="scenery")


def draw_tower(canvas, x, top, width, bottom):
    canvas.create_rectangle(x, top, x + width, bottom, fill="#ffc1dc",
                            outline="#e58ab8", width=2, tags="scenery")
    # سقف مخروطی
    canvas.create_polygon(x - 10, top, x + width / 2, top - 70,
                          x + width + 10, top, fill="#9b5de5",
                          outline="#6f3bb5", tags="scenery")
    # پنجره
    mid = x + width / 2
    canvas.create_arc(mid - 10, top + 20, mid + 10, top + 45, start=0,
                      extent=180, fill="#fff3a0", outline="", tags="scenery")
    canvas.create_rectangle(mid - 10, top + 32, mid + 10, top + 55,
                            fill="#fff3a0", outline="", tags="scenery")


def draw_castle(canvas, theme):
    canvas.create_oval(-200, 450, WIDTH + 200, 800, fill=theme["ground"],
                       outline="", tags="scenery")
    canvas.create_rectangle(320, 330, 580, 470, fill="#ffd6e8",
                            outline="#e58ab8", width=2, tags="scenery")
    draw_tower(canvas, 280, 290, 60, 470)
    draw_tower(canvas, 560, 290, 60, 470)
    draw_tower(canvas, 415, 240, 70, 340)

    # کنگره‌های دیوار
    for x in range(345, 555, 30):
        canvas.create_rectangle(x, 315, x + 18, 330, fill="#ffd6e8",
                                outline="#e58ab8", tags="scenery")

    # در قلعه
    canvas.create_arc(420, 385, 480, 445, start=0, extent=180,
                      fill="#8a4f9e", outline="", tags="scenery")
    canvas.create_rectangle(420, 415, 480, 470, fill="#8a4f9e",
                            outline="", tags="scenery")


def draw_flags(canvas, frame):
    """پرچم‌ها در هر فریم دوباره کشیده می‌شوند تا تکان بخورند"""
    canvas.delete("flag")
    wave = math.sin(frame * 0.2) * 6
    for x, y in [(310, 220), (450, 170), (590, 220)]:
        canvas.create_line(x, y, x, y - 30, fill="white", width=2, tags="flag")
        canvas.create_polygon(x, y - 30, x + 30, y - 24 + wave, x, y - 16,
                              fill="#ff4f9a", tags="flag")
