import tkinter as tk
from collections.abc import Callable
from operator import index
from tkinter import font

# رنگ‌های اصلی
MAIN_BG = "#100B19"
PUZZLE_BG = "#191222"
MOON_BG = "#160F24"
MAIN_BUTTON = "#30203F"
PUZZLE_BUTTON = "#39264D"
MOON_BUTTON = "#493064"
TEXT_COLOR = "#E5DCEC"


# ساخت دکمه اختصاصی
def create_button(
    parent: tk.Misc,
    text: str,
    color: str,
    command: Callable[[], None],
) -> tk.Canvas:

    button = tk.Canvas(
        parent,
        width=180,
        height=48,
        bg=parent.cget("bg"),
        highlightthickness=0,
        bd=0,
        cursor="hand2",
    )

    def draw_button(event):
        button.delete("all")

        width = event.width
        height = event.height
        radius = height / 2

        button.create_rectangle(
            radius, 0,
            width - radius, height,
            fill=color,
            outline=color,
        )

        button.create_oval(
            0, 0,
            height, height,
            fill=color,
            outline=color,
        )

        button.create_oval(
            width - height, 0,
            width, height,
            fill=color,
            outline=color,
        )

        button.create_text(
            width / 2,
            height / 2,
            text=text,
            fill=TEXT_COLOR,
            font=("Arial", 13, "bold"),
        )

    button.bind("<Configure>", draw_button)
    button.bind("<Button-1>", lambda event: command())
    return button

# صفحه اصلی
window = tk.Tk()
window.title("راز سایه ماه")
window.geometry("800x600")
window.minsize(240, 220)
window.configure(bg=MAIN_BG)


# شخصیت راهنمای ماه نقره‌ای
class MoonGuide:

    def __init__(self, parent):
        self.parent = parent
        self.canvas = parent

        # رسم بدنه ماه
        self.moon = self.canvas.create_oval(
            230,230, 70 , 70,
            fill="#D8D8E0",
            outline="#FFFFFF",
            width=3,
        )

        # رسم چشم چپ ماه
        self.left_eye = self.canvas.create_oval(
            105, 115, 135, 150,
            fill="#292536",
            outline="#FFFFFF",
            width=2,
        )
        # رسم چشم راست ماه
        self.right_eye = self.canvas.create_oval(
            165, 115, 195, 150,
            fill="#292536",
            outline="#FFFFFF",
            width=2,
        )

        # رسم مردمک چشم چپ
        self.left_pupil = self.canvas.create_oval(
            113, 123, 127, 140,
            fill="#FFFFFF",
            outline="",
        )

        # رسم مردمک چشم راست
        self.right_pupil = self.canvas.create_oval(
            173, 123, 187, 140,
            fill="#FFFFFF",
            outline="",
        )

        # رسم دهان ماه
        self.mouth = self.canvas.create_arc(
            135, 160, 165, 185,
            start=200,
            extent=140,
            style=tk.ARC,
            outline="#292536",
            width=3,
        )

        # ایجاد درخشش چشم چپ
        self.left_eye_shine = self.canvas.create_oval(
            176, 125, 181,130,
            fill="#FFFFFF",
            outline="",
        )

        # ایجاد درخشش چشم راست
        self.right_eye_shine = self.canvas.create_oval(
            176, 125, 181, 130,
            fill="#FFFFFF",
            outline="",
        )
        # ابروی چپ ماه
        self.left_eyebrow = self.canvas.create_line(
            108, 106,
            120, 101,
            132, 106,
            fill="#292536",
            width=3,
            smooth=True,
        )

        # ابروی راست ماه
        self.right_eyebrow = self.canvas.create_line(
            168, 106,
            180, 101,
            192, 106,
            fill="#292536",
            width=3,
            smooth=True,
        )
# صفحه اتاق ماه خاموش
def open_moon_room():

    moon_window = tk.Toplevel(window)
    moon_window.title("اتاق ماه خاموش")
    moon_window.geometry("700x600")
    moon_window.minsize(400, 220)
    moon_window.configure(bg=MOON_BG)

    # قاب اصلی نمایش ماه و مرحله ها
    stages_area = tk.Frame(moon_window, bg=MOON_BG)
    stages_area.pack(fill="both", expand=True)

    # سطح رسم مرحله ها
    stages_canvas = tk.Canvas(
        stages_area,
        bg=MOON_BG,
        highlightthickness=0
    )

    # نوار اسکرول عمودی
    stages_scrollbar = tk.Scrollbar(
        stages_area,
        orient="vertical",
        command=stages_canvas.yview
    )

    stages_canvas.configure(
        yscrollcommand=stages_scrollbar.set
    )

    stages_scrollbar.pack(side="right", fill="y")
    stages_canvas.pack(side="left", fill="both", expand=True)

    # اندازه و فاصله دایره ها
    stage_size = 62
    stage_gap = 60
    columns = 5

    # رنگ دایره ها
    stages_colors = [
        ("#100B19", "#493062"),
        ("#21152F", "#A66BDF")
    ]

    # محاسبه موقعیت اولیه مرحله ها
    canvas_width = 700
    stage_total_width = (
        columns * stage_size
        + (columns - 1) * stage_gap
    )
    stage_start_x = (canvas_width - stage_total_width) // 2
    stage_start_y = 225

    # رسم ۵۰۰ مرحله
    for stage_number in range(1, 501):

        stage_index = stage_number - 1
        stage_column = stage_index % columns
        stage_row = stage_index // columns

        stage_x = (
            stage_start_x
            + stage_column * (stage_size + stage_gap)
        )

        stage_y = (
            stage_start_y
            + stage_row * (stage_size + stage_gap)
        )

        stage_fill, stage_outline = stages_colors[
            stage_index % len(stages_colors)
        ]

        stages_canvas.create_oval(
            stage_x,
            stage_y,
            stage_x + stage_size,
            stage_y + stage_size,
            fill=stage_fill,
            outline=stage_outline,
            width=2,
            tags="stage_items"
        )

        stages_canvas.create_text(
            stage_x + stage_size / 2,
            stage_y + stage_size / 2,
            text=str(stage_number),
            fill=TEXT_COLOR,
            font=("Arial", 12, "bold"),
            tags="stage_items"
        )

    # ساخت شخصیت ماه روی مرحله ها
    moon_guide = MoonGuide(stages_canvas)

    # اجزای شخصیت ماه
    moon_items = (
        moon_guide.moon,
        moon_guide.left_eye,
        moon_guide.right_eye,
        moon_guide.left_pupil,
        moon_guide.right_pupil,
        moon_guide.mouth,
        moon_guide.left_eye_shine,
        moon_guide.right_eye_shine,
        moon_guide.left_eyebrow,
        moon_guide.right_eyebrow
    )

    # قرار دادن ماه وسط صفحه و پایین تر
    moon_offset_x = 200
    moon_offset_y = 180

    for item in moon_items:
        stages_canvas.move(
            item,
            moon_offset_x,
            moon_offset_y
        )

    # ذخیره عرض قبلی صفحه
    last_canvas_width = [700]

    # تنظیم چیدمان هنگام تغییر اندازه
    def update_scroll_region(event):

        current_width = event.width
        width_change = current_width - last_canvas_width[0]

        if width_change != 0:

            horizontal_move = width_change / 2

            stages_canvas.move(
                "stage_items",
                horizontal_move,
                0
            )

            for item in moon_items:
                stages_canvas.move(
                    item,
                    horizontal_move,
                    0
                )

            last_canvas_width[0] = current_width

        stages_canvas.configure(
            scrollregion=(0, stage_start_y - 25, current_width, stages_canvas.bbox("all")[3])
        )

    # اتصال تغییر اندازه به تابع
    stages_canvas.bind(
        "<Configure>",
        update_scroll_region
    )
# صفحه بخش معمایی
def open_puzzle():

    puzzle_window = tk.Toplevel(window)
    puzzle_window.title("بخش معمایی")
    puzzle_window.geometry("700x600")
    puzzle_window.minsize(240, 220)
    puzzle_window.configure(bg=PUZZLE_BG)

    moon_button = create_button(
        puzzle_window,
        "اتاق ماه خاموش",
        MOON_BUTTON,
        open_moon_room,
    )

    moon_button.place(
        relx=0,
        rely=0.035,
        anchor="nw",
        x=10,
        relwidth=1.0,
        width=-20,
        height=48,
    )


# دکمه بخش معمایی
puzzle_button = create_button(
    window,
    "بخش معمایی",
    MAIN_BUTTON,
    open_puzzle,
)

puzzle_button.place(
    relx=0,
    rely=0.035,
    anchor="nw",
    x=10,
    relwidth=1.0,
    width=-20,
    height=48,
)


# اجرای برنامه
window.mainloop()