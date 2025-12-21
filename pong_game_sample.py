import pyxel
import random

gameend = False

# スコア
score1 = 0
score2 = 0

# 画面サイズ
W = 160
H = 120

# プレイヤー1（パドル1）の位置と大きさ
pad_x = 150
pad_y = 60
pad_w = 5
pad_h = 20

#プレイヤー2（パドル2）の位置と大きさ
pad2_x = 10
pad2_y = 60
pad2_w = 5
pad2_h = 20

# ボールの位置と速さ
ball_x = 80
ball_y = 60
vx = random.choice([-4,-3,-2,-1,1,2,3,4])
vy = random.choice([-4,-3,-2,-1,1,2,3,4])

def update():
    global pad_y, pad2_y, ball_x, ball_y, vx, vy, score1, score2, gameend

    # --- パドルの操作 ---
    if pyxel.btn(pyxel.KEY_UP):
        pad_y -= 2
    if pyxel.btn(pyxel.KEY_DOWN):
        pad_y += 2

    if pyxel.btn(pyxel.KEY_W):
        pad2_y -= 2
    if pyxel.btn(pyxel.KEY_S):
        pad2_y += 2
    # --- ボールの移動 ---
    if not gameend:
        ball_x += vx
        ball_y += vy

    # --- 壁との反射 ---
    if ball_y < 0 or ball_y > W - 3:
        vy = -vy
    if ball_y > 120 or ball_y > H - 3:
        vy = -vy
    if ball_x < 0:
        vx = -vx
    if pad_x > W - 3:
        vy = -vy
    if pad_y < 0:
        pad_y = 0
    if pad_y > H - pad_h:
        pad_y = H - pad_h
    if pad2_y < 0:
        pad2_y = 0
    if pad2_y > H - pad2_h:
        pad2_y = H - pad2_h
    
    # --- パドル1との当たり判定 ---    
    if ((pad_x - 3 <= ball_x and ball_x <= pad_x) and
        (pad_y <= ball_y and ball_y <= pad_y + pad_h)):
        vx = -vx - 0.2

    # ---　パドル2との当たり判定　---
    if ((pad2_x <= ball_x and ball_x <= pad2_x + 3)and
        (pad2_y <= ball_y and ball_y <= pad2_y + pad2_h)):
        vx = -vx + 0.2
    
    # --- 下に落ちたらリセット ---
    if ball_x > W:
        # 初期位置にもどす
        ball_x = 80
        ball_y = 60
        vx = random.choice([-1,1,2])
        vy = random.choice([-1,1,2])
        score1 += 1

    if ball_x < 0:
        # 初期位置にもどす
        ball_x = 80
        ball_y = 60
        vx = random.choice([-1,1,2])
        vy = random.choice([-1,1,2])
        score2 += 1

    if score1 == 5 or score2 == 5:
        gameend = True

def draw():
    pyxel.cls(0)

    # パドル1
    pyxel.rect(pad_x, pad_y, pad_w, pad_h, 7)

    #パドル2
    pyxel.rect(pad2_x, pad2_y, pad2_w, pad2_h, 7)
    # ボール
    pyxel.rect(ball_x, ball_y, 3, 3, 10)

    # スコア表示
    pyxel.text(70, 5, str(score1) + " : " + str(score2), 7)

    #ゲーム終了画面
    if gameend:
        if score1 < score2:
            pyxel.text(60, 50, "player2 WIN", 7)
        if score1 > score2:
            pyxel.text(60, 50, "player1 WIN", 7)



pyxel.init(W, H, title="PONG Sample")
pyxel.run(update, draw)