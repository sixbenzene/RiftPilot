"""RiftPilot 主入口 — 英雄联盟自动化状态机"""

import time
import os

from src.screen import find_on_screen
from src.actions import click, right_click, right_press, right_release

# === 配置 ===
TEMPLATES_DIR = os.path.join(os.path.dirname(__file__), "..", "data", "templates")

# 模板图片路径
TPL_START_GAME = os.path.join(TEMPLATES_DIR, "start_game.png")
TPL_MATCHING = os.path.join(TEMPLATES_DIR, "matching_time.png")
TPL_ACCEPT = os.path.join(TEMPLATES_DIR, "accept.png")
TPL_IN_GAME = os.path.join(TEMPLATES_DIR, "in_game.png")
TPL_FIRST_TARGET = os.path.join(TEMPLATES_DIR, "first_click_target.png")
TPL_VICTORY = os.path.join(TEMPLATES_DIR, "victory.png")
TPL_DEFEAT = os.path.join(TEMPLATES_DIR, "defeat.png")
TPL_BACK_LOBBY = os.path.join(TEMPLATES_DIR, "back_to_lobby.png")

# 持续按住右键的固定坐标（后续根据实际情况修改）
HOLD_RIGHT_X = 960
HOLD_RIGHT_Y = 540

# 检测间隔（秒）
LOOP_INTERVAL = 1.0

# === 状态 ===
STATE_LOBBY = "lobby"
STATE_IN_GAME = "in_game"
STATE_HOLDING = "holding"
STATE_GAME_OVER = "game_over"


def main():
    print("RiftPilot 启动...")
    state = STATE_LOBBY

    while True:
        try:
            if state == STATE_LOBBY:
                state = handle_lobby()

            elif state == STATE_IN_GAME:
                state = handle_in_game()

            elif state == STATE_HOLDING:
                state = handle_holding()

            elif state == STATE_GAME_OVER:
                state = handle_game_over()

        except KeyboardInterrupt:
            print("\n手动停止")
            right_release()
            break
        except Exception as e:
            print(f"异常: {e}")
            time.sleep(LOOP_INTERVAL)

        time.sleep(LOOP_INTERVAL)


def handle_lobby():
    """大厅阶段：开始游戏、接受匹配"""
    # 检测是否有接受按钮（优先级最高，有时间限制）
    pos, _ = find_on_screen(TPL_ACCEPT)
    if pos:
        print("检测到接受按钮，点击接受")
        click(*pos)
        return STATE_LOBBY

    # 检测是否已进入游戏
    pos, _ = find_on_screen(TPL_IN_GAME)
    if pos:
        print("已进入游戏")
        return STATE_IN_GAME

    # 检测开始游戏按钮（且不在匹配中）
    pos_start, _ = find_on_screen(TPL_START_GAME)
    pos_matching, _ = find_on_screen(TPL_MATCHING)
    if pos_start and not pos_matching:
        print("点击开始游戏")
        click(*pos_start)

    return STATE_LOBBY


def handle_in_game():
    """进入游戏：等待后右键点击目标，然后持续按住"""
    print("等待10秒...")
    time.sleep(10)

    # 匹配第一次右键点击的目标
    pos, _ = find_on_screen(TPL_FIRST_TARGET)
    if pos:
        print(f"右键点击目标: {pos}")
        right_click(*pos)
        time.sleep(1)

    # 持续按住右键
    print(f"持续按住右键: ({HOLD_RIGHT_X}, {HOLD_RIGHT_Y})")
    right_press(HOLD_RIGHT_X, HOLD_RIGHT_Y)
    return STATE_HOLDING


def handle_holding():
    """持续按住右键，检测游戏是否结束"""
    pos_v, _ = find_on_screen(TPL_VICTORY)
    pos_d, _ = find_on_screen(TPL_DEFEAT)
    if pos_v or pos_d:
        print("游戏结束，松开右键")
        right_release()
        return STATE_GAME_OVER
    return STATE_HOLDING


def handle_game_over():
    """结算界面：点击回到大厅"""
    pos, _ = find_on_screen(TPL_BACK_LOBBY)
    if pos:
        print("点击回到大厅")
        click(*pos)
        time.sleep(3)
        return STATE_LOBBY
    return STATE_GAME_OVER


if __name__ == "__main__":
    main()
