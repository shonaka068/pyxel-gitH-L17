import pyxel
import time
import random

# 画面サイズ
W = 160
H = 120
CELL = 8  # 1マスの大きさ（8x8）

# グリッドのマス数
GRID_W = W // CELL  # 20
GRID_H = H // CELL  # 15
GRID_W = GRID_W  # 壁の分を引く
# スネークの初期状態（マス単位で管理）
snake = [(10, 7), (9, 7), (8, 7)]  # (x, y) のタプルのリスト
dx = 1  # 移動方向（x）
dy = 0  # 移動方向（y）
speed = 0.2  # 移動のスピード（秒）
point = 0  # スコア
pointup=1

# エサ
food = (5, 5)

# ゲーム状態
game_over = False

# 移動のスピード調整用
last_move_time = time.time()

def place_food():
    """スネークの体と重ならないランダムな位置にエサを置く"""
    global food
    while True:
        x = random.randrange(4, GRID_W)
        y = random.randrange(GRID_H)
        if (x, y) not in snake:
            food = (x, y)
            break


def update():
    global dx, dy, last_move_time, game_over, point, snake, speed, pointup

    # 方向転換（逆走は不可にしている）
    if pyxel.btnp(pyxel.KEY_LEFT) and dx != 1 and game_over == False:
        dx, dy = -1, 0
    if pyxel.btnp(pyxel.KEY_RIGHT) and dx != -1 and game_over == False:
        dx, dy = 1, 0
    if pyxel.btnp(pyxel.KEY_UP) and dy != 1 and game_over == False:
        dx, dy = 0, -1
    if pyxel.btnp(pyxel.KEY_DOWN) and dy != -1 and game_over == False:
        dx, dy = 0, 1

    now = time.time()

    # 0.2秒毎に1マス進む
    if now - last_move_time < speed or game_over == True:
        return
    
    last_move_time = now

    # 新しい頭の位置
    head_x, head_y = snake[0]
    new_x = head_x + dx
    new_y = head_y + dy

    # 壁にぶつかったらゲームオーバー
    if new_x < 4 or new_x >= GRID_W or new_y < 0 or new_y >= GRID_H:
        game_over = True
        print(game_over)
        return

    # 自分の体にぶつかったらゲームオーバー
    if (new_x, new_y) in snake and game_over == False:
        game_over = True
        print(f"Game Over: {game_over}")
        return

    # 頭を先頭に追加
    snake.insert(0, (new_x, new_y))

    # エサを食べたかどうか
    if (new_x, new_y) == food and game_over == False:
        point += pointup
        if speed <= 0.15:
            pointup+=1  # スコアを増やす
        speed -=0.005   # スピードを上げる
        # 体を伸ばす
        place_food()
    else:
        # 何も食べていないので、しっぽを削除して長さを保つ
        snake.pop()


def draw():
    global game_over, snake,point, speed, bx, by, pointup,new_x, new_y
    pyxel.cls(0)

    # エサの描画
    fx, fy = food
    pyxel.rect(fx * CELL, fy * CELL, CELL, CELL, 8)

    # スネークの描画
    for i, (x, y) in enumerate(snake):
        color = 11 if i == 0 else 7  # 頭だけ色を変える
        pyxel.rect(x * CELL, y * CELL, CELL, CELL, color)

    pyxel.rect(0 * CELL, 0, 4 * CELL, H, 7)  # 壁の描画
    pyxel.text(0 * CELL, 1 * CELL, f"Score:{point}", 0)
    if game_over==True:
        pyxel.text(W // 2 - 30, H // 2, "GAME OVER", 8)
        pyxel.text(W // 2 - 40, H // 2 + 10, f"Score: {point}", 8)
        pyxel.text(W // 2 - 40, H // 2 + 20, "Press R to Restart", 8)
        pyxel.text(W // 2 - 40, H // 2 + 30, "Press ESC to Exit", 8)
        if pyxel.btnp(pyxel.KEY_R):
            game_over = False
            print(game_over)
            snake = [(10, 7), (9, 7), (8, 7)]
            point = 0
            speed = 0.2
            head_x, head_y = snake[0]
            new_x = head_x + dx
            new_y = head_y + dy
            place_food()
        if pyxel.btnp(pyxel.KEY_ESCAPE):
            pyxel.quit()

# ゲーム開始
pyxel.init(W, H, title="Snake Sample")
pyxel.run(update, draw)
