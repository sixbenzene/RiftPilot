"""鼠标操作封装模块"""

import time
import pyautogui

# 关闭 pyautogui 的安全暂停（移到角落不中断）
pyautogui.FAILSAFE = False
pyautogui.PAUSE = 0.1


def click(x, y, delay=0.2):
    """左键单击指定坐标"""
    pyautogui.click(x, y)
    time.sleep(delay)


def right_click(x, y, delay=0.2):
    """右键单击指定坐标"""
    pyautogui.rightClick(x, y)
    time.sleep(delay)


def right_press(x, y):
    """右键按下不松手"""
    pyautogui.moveTo(x, y)
    pyautogui.mouseDown(button="right")


def right_release():
    """松开右键"""
    pyautogui.mouseUp(button="right")


def move_to(x, y):
    """移动鼠标到指定坐标"""
    pyautogui.moveTo(x, y)
