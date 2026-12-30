# Zoom lens, 13 elements, 71.5 to 146.5 mm

- lens: US4307943A/table-vi
- source: US4307943A
- example: TABLE VI in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 71.5 to 146.5
- wavelength_um: 0.5876
- reading: AI

## Description

A tele zoom lens by Vivitar for 35 mm film that can be focused close with a short movement. It has a
positive front group for focusing, a negative group and a positive group that move for zooming, and
a fixed group at the back. The focal length is 71.5 to 146.5 mm.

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
| 1 | 71.5 | 1.5 | 22.89 | 3.49 | 39.02916 |
| 2 | 110 | 14.45 | 11.83 | 1.6 | 39.0468 |
| 3 | 146.5 | 20.58 | 1 | 6.3 | 39.1028 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.041 | 2.5 | 1.785 / 26.1 | element 1 |
| 2 | 36.225 | 8.5 | 1.51 / 63.4 | element 2 |
| 3 | -246.043 | 0.2 | air |  |
| 4 | 86.032 | 3 | 1.51 / 63.4 | element 3 |
| 5 | 380.808 | d5 | air |  |
| 6 | -192.163 | 1.5 | 1.658 / 57.3 | element 4 |
| 7 | 51.582 | 2.56 | air |  |
| 8 | -63 | 1.5 | 1.691 / 54.7 | element 5 |
| 9 | 21.99 | 3.6 | 1.785 / 26.1 | element 6 |
| 10 | 67.93 | d10 | air |  |
| 11 | 54.447 | 1.5 | 1.785 / 26.1 | element 7 |
| 12 | 27.783 | 5.5 | 1.54 / 59.7 | element 8 |
| 13 | -85.292 | d13 | air |  |
| 14 | 74.074 | 2.5 | 1.51 / 63.4 | element 9 |
| 15 | -300.882 | 0.2 | air |  |
| 16 | 18.412 | 5 | 1.51 / 63.4 | element 10 |
| 17 | 153.597 | 1.5 | 1.806 / 40.7 | element 11 |
| 18 | 31.629 | 2.25 | air |  |
| 19 | infinity | 26.614 | air | stop |
| 20 | -13.655 | 1.5 | 1.773 / 49.6 | element 12 |
| 21 | -23.408 | 0.2 | air |  |
| 22 | 93.578 | 3.5 | 1.673 / 32.2 | element 13 |
| 23 | -139.289 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 71.5 | mm | 0.286 | printed | TABLE VI in text.md |
| f_2 | focal length | position 2 | 110 | mm | 0.44 | printed | TABLE VI in text.md |
| f_3 | focal length | position 3 | 146.5 | mm | 0.586 | printed | TABLE VI in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The Abbe number of the last lens is printed as 3.22. It is read as 32.2.
- The surface numbers of the file are one higher behind the diaphragm, which has a row of its own
  here.
- The table was read by an AI from the text of the patent and traced before it was taken.
