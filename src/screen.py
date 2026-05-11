"""截图与模板匹配模块"""

import cv2
import numpy as np
from PIL import ImageGrab


def screenshot():
    """截取全屏，返回 BGR numpy 数组"""
    img = ImageGrab.grab()
    return cv2.cvtColor(np.array(img), cv2.COLOR_RGB2BGR)


def load_template(path):
    """加载模板图片"""
    tpl = cv2.imread(path)
    if tpl is None:
        raise FileNotFoundError(f"模板图片不存在: {path}")
    return tpl


def match_template(screen_img, template, threshold=0.8):
    """
    在截图中查找模板，返回匹配中心坐标和置信度。
    未找到返回 (None, 0)。
    """
    result = cv2.matchTemplate(screen_img, template, cv2.TM_CCOEFF_NORMED)
    _, max_val, _, max_loc = cv2.minMaxLoc(result)
    if max_val >= threshold:
        h, w = template.shape[:2]
        cx = max_loc[0] + w // 2
        cy = max_loc[1] + h // 2
        return (cx, cy), max_val
    return None, 0


def find_on_screen(template_path, threshold=0.8):
    """截图并查找模板，返回 (中心坐标, 置信度) 或 (None, 0)"""
    screen_img = screenshot()
    template = load_template(template_path)
    return match_template(screen_img, template, threshold)
