#!/usr/bin/env python
# modified by K.NAKADA (kengo.nakada@gmail.com,kengo.nakada@mat.shimane-u.ac.jp)
"""COBOTTA 文字書字 ese774_frame 同期クライアント例。"""
import time

from glyph_motion.server_fastapi.clients import SyncCobottaWriterClient


# SERVER_IP = "10.170.10.38"  # server2
# SERVER_IP = "10.170.10.41" # server3
SERVER_IP = "10.170.10.60" # server5
SERVER_PORT = 8000
# TEXT = "島根大学"
# TEXT = "島根大学材料エネルギー学部"
# TEXT = "島根大学 尾原研究室"
# TEXT2 = "材料エネルギー学部"


def main() -> None:
    client = SyncCobottaWriterClient(
        # 接続先サーバーのIPアドレス。
        server_ip=SERVER_IP,
        # 接続先サーバーのポート番号。
        server_port=SERVER_PORT,
    )

    client.connect()
    client.reset_error()
    client.take_arm()
    client.motor_on()

    client.set_params(
        # KanjiVGデータを格納したディレクトリ。Noneの場合はサーバー側の既定値を使用する。
        kanjivg_directory=None,
        # 1行分の書字領域の幅（mm）。
        workspace_width=265.0,
        # 1行分の書字領域の高さ（mm）。
        workspace_height=8.0,
        # 1文字に割り当てるセルの幅（mm）。
        cell_width=7.4,
        # 1文字に割り当てるセルの高さ（mm）。
        cell_height=7.4,
        # セル内に描画する文字の高さ（mm）。
        character_height=7.2,
        # 曲線を直線分割するときの分割数。
        curve_division=16,
        # 筆画間でペンを持ち上げる高さ（mm）。
        pen_lift_mm=2.0,
        # pen_lift_mm=17,
        # 文字座標Xをロボット座標へ変換するときの符号。
        robot_x_sign=1.0,
        # 文字座標Yをロボット座標へ変換するときの符号。
        robot_y_sign=1.0,
        # 文字座標のX軸とY軸をロボット座標へ割り当てる際に入れ替えるかどうか。
        robot_swap_xy=True,
        # 横書き時の文字進行方向。縦書き時には使用しない。
        # line_direction="left_to_right",
        line_direction="right_to_left",
        # 文字列を横書きまたは縦書きのどちらで配置するか。
        writing_direction="horizontal",
        # writing_direction="vertical",
        # 改行するときの向き
        # horizontal_new_line_direction="top_to_bottom",
        horizontal_new_line_direction="bottom_to_top",
        # vertical_new_line_direction="right_to_left",
        # vertical_new_line_direction="left_to_right",
        # 縦書き時の文字進行方向。横書き時には使用しない。
        vertical_direction="top_to_bottom",
        # vertical_direction="bottom_to_top",
        # 各文字をセル内で左右反転するかどうか。
        # mirror_horizontal=False,
        mirror_horizontal=True,
        # 各文字をセル内で上下反転するかどうか。
        mirror_vertical=False,
        # mirror_vertical=True,  # bug
        # 筆画を描画するときのロボット速度。
        drawing_speed=35,
        # ペンを上げた状態で移動するときのロボット速度。
        travel_speed=40,
        # ペンを上下させるときのロボット速度。
        pen_speed=20,
        # ロボット動作の加速度設定。
        accel=100,
        # ロボット動作の減速度設定。
        decel=100,
    )

    time.sleep(3)

    client.set_timeout(90)
    client.set_pen_lift_mm(1.3)
    client.set_start_height_mm(1.3)
    client.set_return_to_start(True)
    client.set_new_line(True)

    # client.write("加田祐")
    # client.write("大塚千聖")
    # client.write("尾原研究室")
    # client.write("夏季休業")
    # client.write("山田美優")
    # client.write("末澤誠也")
    #client.write("平野優奈")
    client.write("材料エネルギー学部")
    client.write("保科舞")
    #client.write("")
    # client.write("材料エネルギー学部")
    # client.write("xxxx")

    client.give_arm()
    client.disconnect()


if __name__ == "__main__":
    main()
