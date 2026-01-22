import turtle
import random
import math
import time
import base64
import os

# --- TẠO DỮ LIỆU HÌNH ẢNH (BASE64) ---
# Dữ liệu này giúp tạo ra file .gif mà không cần bạn phải tải ảnh bên ngoài
ship_gif_data = "R0lGODlhKAAoAKEAAP///wAAAP//AP///yH5BAEAAAAALAAAAAAoACgAAAJYhI+py+0Po5y02ouz3rz7D4biSJbmiabqyrbuC8fyTNf2jef6zvf+DwwKh8Si8YhMKpfMpvMJjUqn1Kr1is1qt9yu9wsOi8fksvmMTqvX7Lb7DY/L5/S6/Q6P6wwFADs="
rock_gif_data = "R0lGODlhIAAgAKEAALfX3f///wAAAP///yH5BAEAAAAALAAAAAAgACgAAAIshI+py+0Po5y02ouz3rz7D4biSJbmiabqyrbuC8fyTNf2jef6zvf+DwwKh8QhADs="

def setup_assets():
    with open("player_ship.gif", "wb") as f:
        f.write(base64.b64decode(ship_gif_data))
    with open("asteroid.gif", "wb") as f:
        f.write(base64.b64decode(rock_gif_data))

setup_assets()

# --- CẤU HÌNH MÀN HÌNH ---
wn = turtle.Screen()
wn.setup(width=600, height=650)
wn.bgcolor("#020210") # Màu xanh đen vũ trụ
wn.title("Space Adventure - Clear Graphics")
wn.tracer(0)

# Đăng ký hình ảnh vào hệ thống Turtle
wn.addshape("player_ship.gif")
wn.addshape("asteroid.gif")

# --- NGƯỜI CHƠI (TÀU VŨ TRỤ RÕ NÉT) ---
player = turtle.Turtle()
player.shape("player_ship.gif") # Sử dụng ảnh gif
player.penup()
player.setposition(0, -250)
player_speed = 25

# --- DANH SÁCH THIÊN THẠCH (ĐẠN NÉ) ---
num_bullets = 10
bullets = []
for i in range(num_bullets):
    b = turtle.Turtle()
    b.shape("asteroid.gif") # Sử dụng ảnh thiên thạch
    b.penup()
    b.setposition(random.randint(-280, 280), random.randint(300, 800))
    bullets.append(b)

# --- BIẾN QUẢN LÝ ---
score = 0
falling_speed = 3.0
running = True

# Bảng điểm
score_pen = turtle.Turtle()
score_pen.color("white")
score_pen.penup()
score_pen.hideturtle()
score_pen.setposition(-280, 280)

def draw_score():
    score_pen.clear()
    score_pen.write(f"ĐIỂM: {score} | TỐC ĐỘ: {falling_speed:.1f}", font=("Courier", 14, "bold"))

# --- DI CHUYỂN 4 HƯỚNG ---
def move_left():
    if player.xcor() > -280: player.setx(player.xcor() - player_speed)
def move_right():
    if player.xcor() < 280: player.setx(player.xcor() + player_speed)
def move_up():
    if player.ycor() < 250: player.sety(player.ycor() + player_speed)
def move_down():
    if player.ycor() > -280: player.sety(player.ycor() - player_speed)

wn.listen()
wn.onkey(move_left, "Left"); wn.onkey(move_right, "Right")
wn.onkey(move_up, "Up"); wn.onkey(move_down, "Down")
wn.onkey(move_left, "a"); wn.onkey(move_right, "d")
wn.onkey(move_up, "w"); wn.onkey(move_down, "s")

# --- VÒNG LẶP CHÍNH ---
draw_score()
while running:
    wn.update()
    time.sleep(0.01)

    for b in bullets:
        b.sety(b.ycor() - falling_speed)

        # Khi thiên thạch rơi hết màn hình
        if b.ycor() < -320:
            score += 1
            falling_speed += 0.05
            b.setposition(random.randint(-280, 280), random.randint(300, 600))
            draw_score()

        # Kiểm tra va chạm (Dùng khoảng cách pixel)
        if player.distance(b) < 25:
            running = False

# --- KẾT THÚC ---
wn.bgcolor("#440000")
score_pen.goto(0, 0)
score_pen.write("GAME OVER", align="center", font=("Courier", 30, "bold"))
wn.update()

# Dọn dẹp file khi đóng (tùy chọn)
# os.remove("player_ship.gif")
# os.remove("asteroid.gif")

wn.mainloop()