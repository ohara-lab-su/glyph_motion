# glyph_motion ドキュメント

[![en](https://img.shields.io/badge/lang-en-red.svg)](https://ohara-lab-su.github.io/glyph_motion/en/)
[![ja](https://img.shields.io/badge/lang-ja-yellow.svg)](https://ohara-lab-su.github.io/glyph_motion/ja/)

[![GitHub](https://img.shields.io/badge/GitHub-ohara--lab--su%2Fglyph_motion-181717?logo=github)](https://github.com/ohara-lab-su/glyph_motion/)
[![GitHub Pages](https://img.shields.io/badge/GitHub%20Pages-Documentation-222222?logo=githubpages&logoColor=white)](https://ohara-lab-su.github.io/glyph_motion/ja/)
[![Ohara Lab](https://img.shields.io/badge/Ohara%20Lab-Home-4B5563?logo=homeassistant&logoColor=white)](https://ohara-lab-su.github.io/)
`glyph_motion` は文字の形をロボットがペンで書くための軌跡に変換する。
文字の高さと間隔を指定して各文字を配置し、紙に線を引く動きと、
ペンを上げて次の書き始めまで移動する動きに分ける。

漢字を筆順に沿って書く場合は KanjiVG の筆画を使う。任意のフォントの形を
生かす場合は、文字の輪郭を塗りつぶして中心線を抽出する。中心線から得た経路は
手書きの筆順とは限らない。作成した軌跡は COBOTTA での書字に利用できる。

## 目次

- [思想とデータフロー](concepts.md)
- [インストールと前提](installation.md)
- [APIリファレンス](library/index.md)
- [アルファベットストローク](tutorial/alphabet.md)
- [KanjiVGストローク](tutorial/kanjivg.md)
- [フォント中心線](tutorial/font_to_centerline.md)
- [他のロボットでの利用](other_robots.md)
- [COBOTTA書字](tutorial/cobotta.md)
- [制約と注意事項](limitations.md)


```{toctree}
:hidden:
:maxdepth: 2

concepts
installation
library/index
library/cobotta_writer
library/font_processing
library/stroke
library/viewer
tutorial/alphabet
tutorial/cobotta
tutorial/font_to_centerline
tutorial/kanjivg
other_robots
limitations
api/modules
```
