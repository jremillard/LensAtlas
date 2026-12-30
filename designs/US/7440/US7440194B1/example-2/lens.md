# Projection zoom lens, 12 elements in five groups

- lens: US7440194B1/example-2
- source: US7440194B1
- example: Example 2, tables 3 and 4 in text.md
- type: zoom projection lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

Zoom lens for projectors with a polarizing prism, five groups: negative, positive, positive,
negative, positive. The screen is on the side of surface 1. By Hon Hai Precision Industry Co., Ltd.,
from the patent "Zoom lens for use in projection devices".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d10 | d14 | d21 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 20.12 | 1.82 | 26.93 | 13.702 | 15.406 | 0.21 | 0.2 | 1 |
| 2 | 24.14 | 2.05 | 22.79 | 7.957 | 13.641 | 3.281 | 3.446 | 1 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 82.072 | 4.916 | 1.7023 / 48.5664 | element 1 |
| 2 | -1344.621 | 0.17 | air |  |
| 3 | 63.239 | 1.8 | 1.5131 / 67.7652 | element 2 |
| 4 | 22.918 | 8.968 | air |  |
| 5 | -64.557 | 1.8 | 1.6315 / 50.4312 | element 3 |
| 6 | 32.077 | d6 | air |  |
| 7 | -153.501 | 7 | 1.6807 / 50.9542 | element 4 |
| 8 | -49.356 | 0.17 | air |  |
| 9 | 40.843 | 4.391 | 1.7306 / 31.8018 | element 5 |
| 10 | -446.649 | d10 | air |  |
| 11 | infinity | 0.618 | air | stop |
| 12 | 35.173 | 3.468 | 1.5379 / 65.6053 | element 6 |
| 13 | -25.518 | 1.835 | 1.5736 / 42.4801 | cemented, element 7 |
| 14 | -51.491 | d14 | air |  |
| 15 | 387.75 | 1.726 | 1.785 / 25.7 | element 8 |
| 16 | 23.589 | 5.266 | air |  |
| 17 | -13.857 | 1.846 | 1.7526 / 30.2169 | element 9 |
| 18 | 59.027 | 7.288 | 1.5802 / 62.5994 | cemented, element 10 |
| 19 | -18.948 | 0.17 | air |  |
| 20 | 196.349 | 5.027 | 1.7443 / 43.9698 | element 11 |
| 21 | -41.835 | d21 | air |  |
| 22 | 41.332 | 5.263 | 1.7427 / 44.9509 | element 12 |
| 23 | -470.461 | 4.188 | air |  |
| 24 | infinity | 23 | 1.5168 / 64.1673 | element 13 |
| 25 | infinity | 4 | air |  |
| 26 | infinity | 0.5 | 1.523014 / 58.5876 | element 14 |
| 27 | infinity | 1 | air |  |
| 28 | infinity | 2.2 | 1.5168 / 64.1673 | element 15 |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.12 | mm | 0.06 | printed | Example 2, tables 3 and 4 in text.md |
| f_2 | focal length | position 2 | 24.14 | mm | 0.072 | printed | Example 2, tables 3 and 4 in text.md |
| image_1 | distance of the image from the last surface | position 1 | 1 | mm | 0.3 | printed | Example 2, tables 3 and 4 in text.md |
| image_2 | distance of the image from the last surface | position 2 | 1 | mm | 0.3 | printed | Example 2, tables 3 and 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last face of the table, number 99 in the drawing, is the display. The calculated image for a
  far screen lies 0.1 to 0.25 mm in front of it, which fits a screen a few metres away. The patent
  does not tell the distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
