# Projection zoom lens, 12 elements in five groups

- lens: US7440194B1/example-1
- source: US7440194B1
- example: Example 1, tables 1 and 2 in text.md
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
| 1 | 19.94 | 1.82 | 27.15 | 12.818 | 14.576 | 0.2 | 0.18 | 1 |
| 2 | 23.92 | 2.05 | 22.96 | 7.1 | 12.761 | 3.205 | 3.31 | 1 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 79.971 | 5.035 | 1.6451 / 55.8878 | element 1 |
| 2 | -998.751 | 0.15 | air |  |
| 3 | 67.492 | 1.8 | 1.5569 / 64.1644 | element 2 |
| 4 | 23.691 | 8.847 | air |  |
| 5 | -65.086 | 1.8 | 1.5994 / 54.9599 | element 3 |
| 6 | 31.281 | d6 | air |  |
| 7 | -161.501 | 6.962 | 1.744 / 44.8511 | element 4 |
| 8 | -51.457 | 1.83 | air |  |
| 9 | 40.839 | 4.456 | 1.7491 / 34.8735 | element 5 |
| 10 | -423.711 | d10 | air |  |
| 11 | infinity | 0.15 | air | stop |
| 12 | 34.659 | 3.664 | 1.5354 / 65.8156 | element 6 |
| 13 | -25.822 | 1.5 | 1.5807 / 41.3411 | cemented, element 7 |
| 14 | -51.645 | d14 | air |  |
| 15 | 397.031 | 1.818 | 1.7141 / 29.4552 | element 8 |
| 16 | 21.915 | 5.837 | air |  |
| 17 | -13.929 | 1.501 | 1.754 / 28.7225 | element 9 |
| 18 | 59.422 | 7.391 | 1.5856 / 62.2659 | cemented, element 10 |
| 19 | -19.005 | 0.15 | air |  |
| 20 | 244.496 | 4.966 | 1.744 / 44.8504 | element 11 |
| 21 | -41.299 | d21 | air |  |
| 22 | 40.697 | 5.372 | 1.744 / 44.8504 | element 12 |
| 23 | -416.332 | 3 | air |  |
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
| f_1 | focal length | position 1 | 19.94 | mm | 0.06 | printed | Example 1, tables 1 and 2 in text.md |
| f_2 | focal length | position 2 | 23.92 | mm | 0.072 | printed | Example 1, tables 1 and 2 in text.md |
| image_1 | distance of the image from the last surface | position 1 | 1 | mm | 0.3 | printed | Example 1, tables 1 and 2 in text.md |
| image_2 | distance of the image from the last surface | position 2 | 1 | mm | 0.3 | printed | Example 1, tables 1 and 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last face of the table, number 99 in the drawing, is the display. The calculated image for a
  far screen lies 0.1 to 0.25 mm in front of it, which fits a screen a few metres away. The patent
  does not tell the distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
