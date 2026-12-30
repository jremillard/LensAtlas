# Zoom lens, 13 elements, 101 to 194 mm

- lens: US4307943A/table-v
- source: US4307943A
- example: TABLE V in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 101 to 194
- wavelength_um: 0.5876
- reading: AI

## Description

A tele zoom lens by Vivitar for 35 mm film that can be focused close with a short movement. It has a
positive front group for focusing, a negative group and a positive group that move for zooming, and
a fixed group at the back. The focal length is 101 to 194 mm.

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

| position | focal length | d5 | d10 | d13 | d22 |
|---|---|---|---|---|---|
| 1 | 101 | 2.812 | 29.314 | 3.744 | 54.48116 |
| 2 | 152 | 18.19 | 13.176 | 4.503 | 54.42104 |
| 3 | 194 | 24.58 | 0.3 | 10.99 | 54.38408 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 70.981 | 3 | 1.7847 / 26.06 | element 1 |
| 2 | 45.725 | 10 | 1.5101 / 63.43 | element 2 |
| 3 | -190.826 | 0.3 | air |  |
| 4 | 77.534 | 3.5 | 1.5101 / 63.43 | element 3 |
| 5 | 115.121 | d5 | air |  |
| 6 | -366.358 | 3.829 | 1.8467 / 23.83 | element 4 |
| 7 | -49.175 | 2 | 1.691 / 54.7 | element 5 |
| 8 | 61.777 | 3.961 | air |  |
| 9 | -53.09 | 2 | 1.6583 / 57.26 | element 6 |
| 10 | 255.263 | d10 | air |  |
| 11 | 93.727 | 6.429 | 1.5638 / 60.83 | element 7 |
| 12 | -35.861 | 2 | 1.7847 / 26.06 | element 8 |
| 13 | -71.255 | d13 | air |  |
| 14 | 74.385 | 2.629 | 1.5101 / 63.43 | element 9 |
| 15 | 259.362 | 0.3 | air |  |
| 16 | 26.413 | 5.653 | 1.5101 / 63.43 | element 10 |
| 17 | 366.1 | 2 | 1.8061 / 40.74 | element 11 |
| 18 | 43.497 | 27.063 | air |  |
| 19 | 112.212 | 2.615 | 1.6727 / 32.17 | element 12 |
| 20 | -77.326 | 6.977 | air |  |
| 21 | -24.455 | 2 | 1.7725 / 49.62 | element 13 |
| 22 | -97.188 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 101 | mm | 0.404 | printed | TABLE V in text.md |
| f_2 | focal length | position 2 | 152 | mm | 0.608 | printed | TABLE V in text.md |
| f_3 | focal length | position 3 | 194 | mm | 0.776 | printed | TABLE V in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
