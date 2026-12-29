# 退订求生欲测试 · 手机聊天版

双击「发布助手.html」查看成片和复制文案。两个平台共用「手机聊天版.mp4」。B 站提供 16∶9 和 4∶3 静态图，小红书提供 3∶4 和 9∶16 静态图。发布包只收录视频、封面、文案和离线助手。上一版仍在上级目录。

全片 4 分 12 秒，1080 × 1920，30 fps，7560 帧。根据本次六轮对话在本地绘制手机屏幕动画。输入时机、按键、候选词、等待和滚动均为模拟。省去称呼中的姓名，将表格改为列表，省去统计表的图标，十条子代理回答保留原文。背景音乐重用上一版 Sound 生成的器乐，另配程序制作的按键和发送音。无配音。

### 画面与参考

- [参考视频](https://www.bilibili.com/video/BV1rt25zVEmT/) 存在上级目录的素材中。本版参考其深色键盘、蓝色气泡和输入节奏，未使用原片音视频片段。
- 封面是为本版生成的白龙娘同人静态插画，未使用网上模型或图集。正片保持纯聊天画面。
- [ZipZipPipe 原设](https://www.bilibili.com/opus/1233069202138464289) · [三视图](https://www.bilibili.com/opus/1238613841710940181) · [Q 版图集记录](https://github.com/legeling/awesome-codex-pet/issues/246)。这些链接仅供查阅，不附带第三方素材授权。

### 本地重建

Windows、Python 3.13、Pillow、NumPy、FFmpeg，系统字体 Microsoft YaHei、Segoe UI Emoji、Noto Sans SC。无需 Blender。请在本文件所在目录按序运行，注意会覆盖本版本导出文件。

1. 在 制作/script.py 改对话和输入，运行 `python 制作/script.py` 生成对话稿。
2. `python 制作/phone.py` 更新预览，带 `make` 参数重建视频和混音。
3. `python 制作/cover.py` 输出四张封面。
4. 修改 制作/pack.py 内的文案和章节，再运行 `python 制作/pack.py` 导出发布包。

