from pico2d import *

#완성

open_canvas()
back_ground = load_image('TUK_GROUND.png')
character = load_image('animation_sheet.png')

# 화면 벗어나지 않게 하기

x,y = 400, 300
dir_x, dir_y = 0, 0
running = True

# 프레임 튜플 만들기

frame_width = character.w // 8
frame_height = character.h // 4
frame = 0

# 캐릭터 가만있는 상태
state = 'idle'
direction = 'right'



def handle_events():
    global running, dir_x, dir_y, direction
    # 상하좌우 키보드 키 구현
    events = get_events()
    for event in events:
        if event.type == SDL_QUIT:
            running = False
        elif event.type == SDL_KEYDOWN:
            if event.key == SDLK_RIGHT:
                dir_x += 1
                direction = 'right'
            elif event.key == SDLK_LEFT:
                dir_x -= 1
                direction = 'left'
            elif event.key == SDLK_UP:
                dir_y += 1
            elif event.key == SDLK_DOWN:
                dir_y -= 1
        elif event.type == SDL_KEYUP:
            if event.key == SDLK_RIGHT:
                dir_x -= 1
            elif event.key == SDLK_LEFT:
                dir_x += 1
            elif event.key == SDLK_UP:
                dir_y -= 1
            elif event.key == SDLK_DOWN:
                dir_y += 1


while running:
    handle_events()
    x += dir_x * 5
    y += dir_y * 5

    # 안 움직일 때, 즉 dir_x,dir_y가 0일 때 idle
    if dir_x == 0 and dir_y == 0:
        state = 'idle'
    else:
        state = 'run'

    if x<30:
        x = 30
    elif x > 770:
        x = 770
    if y < 40:
        y = 40
    elif y > 560:
        y = 560

    back_ground.draw(400,300)

    if state == 'idle':
        row = 0 if direction == 'right' else 1
    else:
        row = 2 if direction == 'right' else 3

    fx = frame * frame_width
    fy = character.h - (row + 1) * frame_height

    character.clip_draw(fx, fy, frame_width, frame_height, x, y)

    update_canvas()
    frame = (frame + 1) % 8

    delay(0.05)


close_canvas()

