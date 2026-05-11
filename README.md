# RiftPilot

英雄联盟自动化挂机工具，基于 OpenCV 模板匹配 + pyautogui 鼠标操作。

## 目录结构

```
RiftPilot/
├── data/
│   └── templates/      # 模板截图（按钮、标识）
├── src/
│   ├── main.py         # 主循环状态机
│   ├── screen.py       # 截图 + 模板匹配
│   └── actions.py      # 鼠标操作封装
├── tests/
├── scripts/
├── docs/
├── requirements.txt
└── start.sh
```

## 环境搭建

```bash
uv venv --python 3.10
source .venv/bin/activate
uv pip install -r requirements.txt
```

## 快速启动

```bash
./start.sh
```

## 运行流程

1. **大厅** — 检测到"开始游戏"按钮且无匹配计时，点击开始
2. **接受匹配** — 检测到"接受"按钮，点击接受
3. **进入游戏** — 等待10秒，右键点击目标，然后持续按住右键
4. **游戏结束** — 检测到胜利/失败，松开右键
5. **结算** — 点击"回到大厅"，回到步骤1循环

## 模板图片清单

放入 `data/templates/` 目录：

| 文件名 | 说明 |
|--------|------|
| `start_game.png` | 开始游戏按钮 |
| `matching_time.png` | 匹配计时器 |
| `accept.png` | 接受按钮 |
| `in_game.png` | 游戏内标识 |
| `first_click_target.png` | 进游戏后第一次右键点击的目标 |
| `victory.png` | 胜利标识 |
| `defeat.png` | 失败标识 |
| `back_to_lobby.png` | 回到大厅按钮 |

## 配置

在 `src/main.py` 顶部修改：

- `HOLD_RIGHT_X`, `HOLD_RIGHT_Y` — 持续按住右键的坐标
- `LOOP_INTERVAL` — 检测循环间隔（默认1秒）
