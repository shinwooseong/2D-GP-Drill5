from pico2d import *


open_canvas()
back_ground = load_image('TUK_GROUND.png')
character = load_image('animation_sheet.png')

# 화면 벗어나지 않게 하기


def handle_events():
    global running
    # 상하좌우 키보드 키 구현



 running = True

while running:
    handle_events()

close_canvas()

