# Projection zoom lens, 12 elements in five groups

- lens: US7440194B1/example-3
- source: US7440194B1
- example: Example 3, tables 5 and 6 in text.md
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
| 1 | 20.05 | 1.84 | 27.11 | 13.567 | 15.678 | 0.21 | 0.2 | 1 |
| 2 | 24.06 | 2.09 | 22.86 | 7.962 | 13.76 | 3.281 | 3.576 | 1 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 79.997 | 4.758 | 1.6879 / 50.1164 | element 1 |
| 2 | -4583.001 | 0.353 | air |  |
| 3 | 60.664 | 1.8 | 1.5382 / 65.5839 | element 2 |
| 4 | 22.373 | 8.82 | air |  |
| 5 | -67.588 | 1.8 | 1.6376 / 56.2887 | element 3 |
| 6 | 31.666 | d6 | air |  |
| 7 | -144.43 | 7 | 1.6885 / 50.0393 | element 4 |
| 8 | -46.511 | 0.17 | air |  |
| 9 | 40.133 | 4.371 | 1.7346 / 34.607 | element 5 |
| 10 | -800.197 | d10 | air |  |
| 11 | infinity | 0.17 | air | stop |
| 12 | 35.664 | 3.542 | 1.5362 / 65.747 | element 6 |
| 13 | -24.865 | 1.737 | 1.5775 / 42.1955 | cemented, element 7 |
| 14 | -49.067 | d14 | air |  |
| 15 | 295.347 | 1.931 | 1.7544 / 27.6128 | element 8 |
| 16 | 22.836 | 5.871 | air |  |
| 17 | -13.832 | 1.543 | 1.7529 / 29.9514 | element 9 |
| 18 | 57.817 | 7.371 | 1.5779 / 62.747 | cemented, element 10 |
| 19 | -18.979 | 0.17 | air |  |
| 20 | 173.897 | 5.237 | 1.744 / 44.8504 | element 11 |
| 21 | -41.247 | d21 | air |  |
| 22 | 42.322 | 5.064 | 1.744 / 44.8504 | element 12 |
| 23 | -610.59 | 4.028 | air |  |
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
| f_1 | focal length | position 1 | 20.05 | mm | 0.06 | printed | Example 3, tables 5 and 6 in text.md |
| f_2 | focal length | position 2 | 24.06 | mm | 0.072 | printed | Example 3, tables 5 and 6 in text.md |
| image_1 | distance of the image from the last surface | position 1 | 1 | mm | 0.3 | printed | Example 3, tables 5 and 6 in text.md |
| image_2 | distance of the image from the last surface | position 2 | 1 | mm | 0.3 | printed | Example 3, tables 5 and 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the radius of surface 17 is printed 13.832 and taken as -13.832, like -13.929
  and -13.857 in the other two examples. As printed the focal length would be 8.8 mm; with the minus
  sign it follows at both positions.
- The last face of the table, number 99 in the drawing, is the display. The calculated image for a
  far screen lies 0.1 to 0.25 mm in front of it, which fits a screen a few metres away. The patent
  does not tell the distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
