#!/bin/bash
# 下载手写字体（Google Fonts，OFL 开源许可），打包前运行一次
# Caveat       —— 历史页、设置页等正文
# Caveat Brush —— 首页大数字、按钮（笔触更粗，远看更清楚）
# 用法：在项目根目录运行  bash get_font.sh
set -e
mkdir -p src/common/fonts
curl -L -o src/common/fonts/Caveat.ttf \
  "https://github.com/google/fonts/raw/main/ofl/caveat/Caveat%5Bwght%5D.ttf"
curl -L -o src/common/fonts/CaveatBrush.ttf \
  "https://github.com/google/fonts/raw/main/ofl/caveatbrush/CaveatBrush-Regular.ttf"
echo "字体已下载到 src/common/fonts/"
ls -la src/common/fonts/
