# glyph_motion Documentation

[![en](https://img.shields.io/badge/lang-en-red.svg)](https://ohara-lab-su.github.io/glyph_motion/en/)
[![ja](https://img.shields.io/badge/lang-ja-yellow.svg)](https://ohara-lab-su.github.io/glyph_motion/ja/)

[![GitHub](https://img.shields.io/badge/GitHub-ohara--lab--su%2Fglyph_motion-181717?logo=github)](https://github.com/ohara-lab-su/glyph_motion/)
[![GitHub Pages](https://img.shields.io/badge/GitHub%20Pages-Documentation-222222?logo=githubpages&logoColor=white)](https://ohara-lab-su.github.io/glyph_motion/en/)
[![Ohara Lab](https://img.shields.io/badge/Ohara%20Lab-Home-4B5563?logo=homeassistant&logoColor=white)](https://ohara-lab-su.github.io/index.en.html)
`glyph_motion` converts text into pen paths for a robot. It positions
characters at the requested height and spacing and separates each drawing
stroke from the pen-up travel to the start of the next stroke.

Use KanjiVG to follow the stroke order of a kanji character. To reproduce
a particular typeface, extract centerlines from its filled outlines. The
resulting paths may differ from handwritten stroke order. The paths can
drive a COBOTTA robot fitted with a pen.

## Contents

- [Concepts and Data Flow](concepts.md)
- [Installation and Prerequisites](installation.md)
- [API Reference](library/index.md)
- [Alphabet Strokes](tutorial/alphabet.md)
- [KanjiVG Strokes](tutorial/kanjivg.md)
- [Font Centerlines](tutorial/font_to_centerline.md)
- [Using Other Robots](other_robots.md)
- [COBOTTA Writing](tutorial/cobotta.md)
- [Limitations and Precautions](limitations.md)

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
