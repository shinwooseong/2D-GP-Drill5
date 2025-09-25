from pico2d import *


open_canvas()
back_ground = load_image('TUK_GROUND.png')
character = load_image('animation_sheet.png')

# 화면 벗어나지 않게 하기

x,y = 400, 300
dir_x, dir_y = 0, 0
running = True

def handle_events():
    global running, dir_x, dir_y
    # 상하좌우 키보드 키 구현
    events = get_events()




while running:
    handle_events()

close_canvas()

