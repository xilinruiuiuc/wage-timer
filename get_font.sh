#!/bin/bash
# 下载手写字体 Caveat（Google Fonts，OFL 开源许可），打包前运行一次
# 用法：在项目根目录运行  bash get_font.sh
set -e
mkdir -p src/common/fonts
curl -L -o src/common/fonts/Caveat.ttf \
  "https://github.com/google/fonts/raw/main/ofl/caveat/Caveat%5Bwght%5D.ttf"
echo "字体已下载到 src/common/fonts/Caveat.ttf"
