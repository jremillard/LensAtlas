# Zoom lens, 13 elements, 101 to 195 mm

- lens: US4307943A/table-i
- source: US4307943A
- example: TABLE I in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 101 to 195
- wavelength_um: 0.5876
- reading: AI

## Description

A tele zoom lens by Vivitar for 35 mm film that can be focused close with a short movement. It has a
positive front group for focusing, a negative group and a positive group that move for zooming, and
a fixed group at the back. The focal length is 101 to 195 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 19.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d5 | d10 | d13 | d23 |
|---|---|---|---|---|---|
| 1 | 101 | 2.81 | 31.68 | 3.72 | 39.09288 |
| 2 | 152 | 18.84 | 14.89 | 4.5 | 39.00299 |
| 3 | 195 | 25.51 | 1.33 | 11.37 | 38.99228 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 69.077 | 3 | 1.7847 / 26.06 | element 1 |
| 2 | 44.817 | 10 | 1.5101 / 63.43 | element 2 |
| 3 | -213.552 | 0.3 | air |  |
| 4 | 92.077 | 3.5 | 1.5101 / 63.43 | element 3 |
| 5 | 142.825 | d5 | air |  |
| 6 | 600.754 | 2 | 1.6583 / 57.26 | element 4 |
| 7 | 69.943 | 3.5 | air |  |
| 8 | -71.613 | 2 | 1.691 / 54.7 | element 5 |
| 9 | 32.133 | 4.76 | 1.8467 / 23.83 | element 6 |
| 10 | 76.984 | d10 | air |  |
| 11 | 74.163 | 2 | 1.7847 / 26.06 | element 7 |
| 12 | 39.674 | 6.29 | 1.5638 / 60.83 | element 8 |
| 13 | -96.905 | d13 | air |  |
| 14 | 78.588 | 3 | 1.5101 / 63.43 | element 9 |
| 15 | 693.028 | 0.3 | air |  |
| 16 | 26.46 | 5.826 | 1.5101 / 63.43 | element 10 |
| 17 | 427.148 | 2 | 1.8061 / 40.74 | element 11 |
| 18 | 45.219 | 4.81 | air |  |
| 19 | infinity | 40.26 | air | stop |
| 20 | -18.927 | 2 | 1.7725 / 49.62 | element 12 |
| 21 | -53.001 | 0.3 | air |  |
| 22 | 412.053 | 3.42 | 1.6727 / 32.17 | element 13 |
| 23 | -53.841 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 101 | mm | 0.404 | printed | TABLE I in text.md |
| f_2 | focal length | position 2 | 152 | mm | 0.608 | printed | TABLE I in text.md |
| f_3 | focal length | position 3 | 195 | mm | 0.78 | printed | TABLE I in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The surface numbers of the file are one higher behind the diaphragm, which has a row of its own
  here.
- The table was read by an AI from the text of the patent and traced before it was taken.
