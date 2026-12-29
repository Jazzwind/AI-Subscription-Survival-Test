# 退订求生欲测试 · 白龙娘版

本版沿用第一版的 61 秒时间线、横竖构图和配乐。对白按整句弹出，取消打字声和逐字输入。机器人换成用户提供的白龙娘图集动画。

- 两个平台的成片、封面和文案分别放在 B站、小红书目录。双击「发布助手.html」可以切换预览。「双平台发布包.zip」不含原始图库。
- 原始素材库在上一级的「素材/AI娘素材库」，完整归档为「素材/AI娘素材库-原始归档.zip」。清单在「核验/AI娘素材库-原始清单.csv」。原图集为 contact-sheet.png，1536 × 2530，单格 192 × 208，带棋盘底。渲染脚本按动作读取图集、去除背景，保留原文件。放大后边缘会有一定颗粒感。
- 原设参考 [ZipZipPipe](https://www.bilibili.com/opus/1233069202138464289)，Q 版图集作者 [tenghuan123](https://github.com/legeling/awesome-codex-pet/issues/246)。该图集的[项目记录](https://github.com/legeling/awesome-codex-pet/blob/022aea52f75841d31f57b7596479ebb425480a50/pets/gpt-dragon-girl--tenghuan123/submission.json)标注仅限非商业使用。
- Windows 上使用 Python、NumPy、OpenCV、Pillow、FFmpeg 与 Noto Sans SC。保持相邻的素材库路径，在此目录按序运行下列命令，覆盖本版的导出文件。

```powershell
python 制作/art.py
python 制作/movie.py
python 制作/publish.py
```

角色动作时间点在 制作/dragon.py 的 clips 列表，台词在 制作/timeline.py，发布文案在 制作/publish.py。
