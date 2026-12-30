# Zoom lens, 12 elements, 72 to 150 mm

- lens: US4307943A/table-iii
- source: US4307943A
- example: TABLE III in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72 to 150
- wavelength_um: 0.5876
- reading: AI

## Description

A tele zoom lens by Vivitar for 35 mm film that can be focused close with a short movement. It has a
positive front group for focusing, a negative group and a positive group that move for zooming, and
a fixed group at the back. The focal length is 72 to 150 mm.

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
| 1 | 72 | 1.6 | 27.051 | 0.3 | 39.1927 |
| 2 | 111 | 14.289 | 13.162 | 1.5 | 39.06051 |
| 3 | 150 | 19.843 | 0.3 | 8.809 | 38.93529 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.296 | 3 | 1.7847 / 26.06 | element 1 |
| 2 | 41.37 | 12.806 | 1.4875 / 70.44 | element 2 |
| 3 | -266.277 | 0.3 | air |  |
| 4 | 86.478 | 4.095 | 1.4875 / 70.44 | element 3 |
| 5 | 2731.894 | d5 | air |  |
| 6 | -259.053 | 2 | 1.691 / 54.7 | element 4 |
| 7 | 65.984 | 2.805 | air |  |
| 8 | -71.603 | 2 | 1.7433 / 49.22 | element 5 |
| 9 | 24.73 | 4.755 | 1.8467 / 23.83 | element 6 |
| 10 | 72.248 | d10 | air |  |
| 11 | 49.336 | 2 | 1.8467 / 23.83 | element 7 |
| 12 | 25.951 | 6.287 | 1.6667 / 48.3 | element 8 |
| 13 | -133.121 | d13 | air |  |
| 14 | 22.123 | 5.381 | 1.4875 / 70.44 | element 9 |
| 15 | -684.989 | 2 | 1.8042 / 46.5 | element 10 |
| 16 | 66.251 | 29.67 | air |  |
| 17 | -14.503 | 2 | 1.531 / 58.2 | element 11 |
| 18 | -31.216 | 0.3 | air |  |
| 19 | 120.523 | 2.35 | 1.8042 / 46.5 | element 12 |
| 20 | -189.269 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72 | mm | 0.288 | printed | TABLE III in text.md |
| f_2 | focal length | position 2 | 111 | mm | 0.444 | printed | TABLE III in text.md |
| f_3 | focal length | position 3 | 150 | mm | 0.6 | printed | TABLE III in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The line of the last lens has lost its index; only the Abbe number 46.50 is left. The index 1.8042
  of the other glass with that Abbe number is used. With it all three focal lengths fit within 0.2
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
