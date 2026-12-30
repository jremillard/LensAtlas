# Zoom lens, 12 elements, 72 to 203 mm

- lens: US4307943A/table-iv
- source: US4307943A
- example: TABLE IV in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72 to 203
- wavelength_um: 0.5876
- reading: AI

## Description

A tele zoom lens by Vivitar for 35 mm film that can be focused close with a short movement. It has a
positive front group for focusing, a negative group and a positive group that move for zooming, and
a fixed group at the back. The focal length is 72 to 203 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 14. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d5 | d10 | d13 | d20 |
|---|---|---|---|---|---|
| 1 | 72 | 1.5 | 49.045 | 0.3 | 39.17043 |
| 2 | 150 | 30.76 | 18.585 | 1.5 | 39.02014 |
| 3 | 203 | 36.664 | 0.3 | 13.881 | 38.97265 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 87.504 | 3 | 1.7847 / 26.06 | element 1 |
| 2 | 57.456 | 12.806 | 1.4875 / 70.44 | element 2 |
| 3 | -576.167 | 0.3 | air |  |
| 4 | 110.904 | 3.5 | 1.4875 / 70.44 | element 3 |
| 5 | -1960.632 | d5 | air |  |
| 6 | -829.304 | 2 | 1.691 / 54.7 | element 4 |
| 7 | 84.246 | 3.075 | air |  |
| 8 | -91.582 | 2 | 1.7433 / 49.22 | element 5 |
| 9 | 29.357 | 4.7555 | 1.8467 / 23.83 | element 6 |
| 10 | 80.962 | d10 | air |  |
| 11 | 76.817 | 2 | 1.8467 / 23.83 | element 7 |
| 12 | 36.571 | 6.287 | 1.6667 / 48.3 | element 8 |
| 13 | -118.534 | d13 | air |  |
| 14 | 25.919 | 7 | 1.4875 / 70.44 | element 9 |
| 15 | -154.92 | 2 | 1.8042 / 46.5 | element 10 |
| 16 | 92.608 | 39.753 | air |  |
| 17 | -17.481 | 2 | 1.8042 / 46.5 | element 11 |
| 18 | -37.44 | 2.029 | air |  |
| 19 | 251.831 | 2.452 | 1.7495 / 35.04 | element 12 |
| 20 | -69.558 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72 | mm | 0.288 | printed | TABLE IV in text.md |
| f_2 | focal length | position 2 | 150 | mm | 0.6 | printed | TABLE IV in text.md |
| f_3 | focal length | position 3 | 203 | mm | 0.812 | printed | TABLE IV in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
