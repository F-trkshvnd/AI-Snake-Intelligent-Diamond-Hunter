import os
import sys
import time
import random
import msvcrt
import unicodedata
from collections import deque

# تنظیمات بازی

W, H = 30, 15
BOARD_WIDTH = W * 2

TOTAL_DIAMONDS = 8
SPEED = 0.12

HEAD = "🐍"
BODY = "🟢"
FOOD = "💎"
EMPTY = "　"

CYAN = "\033[96m"
YELLOW = "\033[93m"
GREEN = "\033[92m"
RED = "\033[91m"
WHITE = "\033[97m"
RESET = "\033[0m"

os.system("")

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")


# محاسبه عرض واقعی متن و ایموجی

def display_width(text):
    width = 0

    for char in text:

        if unicodedata.combining(char):
            continue

        if char in ("\ufe0f", "\ufe0e", "\u200d"):
            continue

        if ord(char) >= 0x1F000:
            width += 2

        elif unicodedata.east_asian_width(char) in ("W", "F"):
            width += 2

        else:
            width += 1

    return width


# رسم کادر

def border_top():
    print(CYAN + "╔" + "═" * BOARD_WIDTH + "╗" + RESET)


def border_middle():
    print(CYAN + "╠" + "═" * BOARD_WIDTH + "╣" + RESET)


def border_bottom():
    print(CYAN + "╚" + "═" * BOARD_WIDTH + "╝" + RESET)


def box_line(text="", color=WHITE):

    space = BOARD_WIDTH - display_width(text)

    if space < 0:
        text = text[:BOARD_WIDTH]
        space = BOARD_WIDTH - display_width(text)

    left = space // 2
    right = space - left

    print(
        CYAN + "║" + RESET +
        " " * left +
        color + text + RESET +
        " " * right +
        CYAN + "║" + RESET
    )


# صفحه شروع

def start_screen():

    os.system("cls")

    print("\n\n")

    border_top()

    box_line("🐍 S N A K E 🐍", YELLOW)

    border_middle()

    box_line("Welcome to Diamond Hunt!", WHITE)
    box_line("AI will play automatically!", GREEN)
    box_line("Collect all 8 diamonds 💎", YELLOW)

    border_middle()

    box_line("Press any key to start", WHITE)
    box_line("Press Q anytime to quit", WHITE)

    border_bottom()

    print("\n")

    msvcrt.getch()


# ساخت الماس

def create_star(body, stars):

    free_cells = [
        (x, y)
        for x in range(W)
        for y in range(H)
        if (x, y) not in body
        and (x, y) not in stars
    ]

    if not free_cells:
        return False

    stars.append(random.choice(free_cells))

    return True


# هوش مصنوعی BFS

def ai_move(body, stars):

    start = body[0]

    queue = deque([(start, [])])

    visited = {start}

    directions = [
        (0, -1),
        (0, 1),
        (-1, 0),
        (1, 0)
    ]

    blocked = set(body[:-1])

    while queue:

        current, path = queue.popleft()

        if current in stars and path:
            return path[0]

        for dx, dy in directions:

            nx = (current[0] + dx) % W
            ny = (current[1] + dy) % H

            next_pos = (nx, ny)

            if next_pos in visited:
                continue

            if next_pos in blocked:
                continue

            visited.add(next_pos)

            queue.append((
                next_pos,
                path + [next_pos]
            ))

    # پیدا کردن یک حرکت جایگزین امن

    for dx, dy in directions:

        nx = (start[0] + dx) % W
        ny = (start[1] + dy) % H

        next_pos = (nx, ny)

        if next_pos not in blocked:
            return next_pos

    return None


# رسم صفحه بازی

def draw_board(body, stars, score, collected):

    os.system("cls")

    print()
    box_line("🐍 SNAKE AI - DIAMOND HUNT 💎", YELLOW)
    print()

    border_top()

    for y in range(H):

        line = ""

        for x in range(W):

            pos = (x, y)

            if pos == body[0]:
                line += HEAD

            elif pos in body:
                line += BODY

            elif pos in stars:
                line += FOOD

            else:
                line += EMPTY

        print(
            CYAN + "║" + RESET +
            line +
            CYAN + "║" + RESET
        )

    border_middle()

    status = (
        f"Score: {score} | "
        f"Diamonds: {collected}/{TOTAL_DIAMONDS} | "
        f"Length: {len(body)}"
    )

    status = status[:BOARD_WIDTH].ljust(BOARD_WIDTH)

    print(
        CYAN + "║" + RESET +
        GREEN + status + RESET +
        CYAN + "║" + RESET
    )

    border_bottom()

    print()
    print(WHITE + "🤖 AI MODE | Press Q to quit" + RESET)


# صفحه برنده شدن

def win_screen(score, length):

    os.system("cls")

    print("\n\n")

    border_top()

    box_line("🏆 YOU WIN! 🏆", GREEN)

    border_middle()

    box_line("ALL DIAMONDS COLLECTED!", YELLOW)

    box_line(f"Final Score: {score}", WHITE)

    box_line(f"Snake Length: {length}", WHITE)

    border_middle()

    box_line("THE AI IS THE CHAMPION!", GREEN)

    border_bottom()


# صفحه باخت

def game_over(score, length):

    os.system("cls")

    print("\n\n")

    border_top()

    box_line("💀 GAME OVER 💀", RED)

    border_middle()

    box_line(f"Score: {score}", YELLOW)

    box_line(f"Length: {length}", WHITE)

    border_bottom()


# اجرای بازی

def play_game():

    x, y = 10, 7

    body = [(x, y)]

    stars = []

    score = 0
    collected = 0

    for _ in range(TOTAL_DIAMONDS):
        create_star(body, stars)

    while True:

        # بررسی خروج با Q

        if msvcrt.kbhit():

            key = msvcrt.getch().lower()

            if key == b'q':
                return "quit", score, len(body)

        # حرکت هوش مصنوعی

        next_pos = ai_move(body, stars)

        if next_pos is None:

            return "gameover", score, len(body)

        growing = next_pos in stars

        collision_body = body if growing else body[:-1]

        # جلوگیری از برخورد با بدن

        if next_pos in collision_body:

            return "gameover", score, len(body)

        # حرکت مار

        body.insert(0, next_pos)

        # خوردن الماس

        if growing:

            stars.remove(next_pos)

            score += 10
            collected += 1

            # بررسی برنده شدن

            if collected == TOTAL_DIAMONDS:

                return "win", score, len(body)

        else:

            body.pop()

        # نمایش بازی

        draw_board(
            body,
            stars,
            score,
            collected
        )

        time.sleep(SPEED)


# برنامه اصلی

if __name__ == "__main__":

    try:

        while True:

            start_screen()

            result, score, length = play_game()

            if result == "quit":
                break

            elif result == "win":

                win_screen(score, length)

            else:

                game_over(score, length)

            print("\nPress R to restart or Q to quit.")

            while True:

                key = msvcrt.getch().lower()

                if key == b'r':
                    break

                elif key == b'q':
                    sys.exit()

    except KeyboardInterrupt:
        pass

    finally:

        print("\033[?25h", end="")

        os.system("cls")

        print("Thanks for playing Snake AI! 🐍")