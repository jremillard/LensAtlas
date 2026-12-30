# Zoom lens, 12 elements, 76 to 201 mm

- lens: US4307943A/table-ii
- source: US4307943A
- example: TABLE II in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 76 to 201
- wavelength_um: 0.5876
- reading: AI

## Description

A tele zoom lens by Vivitar for 35 mm film that can be focused close with a short movement. It has a
positive front group for focusing, a negative group and a positive group that move for zooming, and
a fixed group at the back. The focal length is 76 to 201 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 17.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d5 | d10 | d13 | d21 |
|---|---|---|---|---|---|
| 1 | 76 | 1.73 | 37.58 | 12.09 | 39.02088 |
| 2 | 125 | 26.25 | 23.15 | 2 | 39.01811 |
| 3 | 201 | 39.92 | 1.48 | 10 | 39.06832 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 100.12 | 3 | 1.785 / 26.1 | element 1 |
| 2 | 58.56 | 7.34 | 1.51 / 63.4 | element 2 |
| 3 | infinity | 0.3 | air |  |
| 4 | 97.87 | 5.15 | 1.51 / 63.4 | element 3 |
| 5 | -539.86 | d5 | air |  |
| 6 | -205.76 | 1.5 | 1.72 / 50.3 | element 4 |
| 7 | 70.027 | 3.74 | air |  |
| 8 | -84.552 | 1.5 | 1.72 / 50.3 | element 5 |
| 9 | 27.698 | 4.51 | 1.785 / 25.7 | element 6 |
| 10 | 126.25 | d10 | air |  |
| 11 | 104.624 | 6.08 | 1.487 / 70.4 | element 7 |
| 12 | -32.924 | 1.2 | 1.785 / 26.1 | element 8 |
| 13 | -51.566 | d13 | air |  |
| 14 | 32.652 | 6.24 | 1.573 / 57.5 | element 9 |
| 15 | -85.34 | 2 | 1.806 / 40.7 | element 10 |
| 16 | 175.96 | 4.81 | air |  |
| 17 | infinity | 42.66 | air | stop |
| 18 | -19.451 | 2 | 1.804 / 46.5 | element 11 |
| 19 | -37.265 | 0.3 | air |  |
| 20 | 101.789 | 2.27 | 1.673 / 32.2 | element 12 |
| 21 | -300.14 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 76 | mm | 0.304 | printed | TABLE II in text.md |
| f_2 | focal length | position 2 | 125 | mm | 0.5 | printed | TABLE II in text.md |
| f_3 | focal length | position 3 | 201 | mm | 0.804 | printed | TABLE II in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius of S6 is printed as 205.760, also in the claims. Used here: -205.760. The surface is
  concave to the front in four of the other five tables. With the minus sign all three focal lengths
  fit within 0.1 % and the image stays in place; without it they are 16 to 50 % off.
- The Abbe number of the last lens is printed as 3.22. It is read as 32.2.
- The surface numbers of the file are one higher behind the diaphragm, which has a row of its own
  here.
- The table was read by an AI from the text of the patent and traced before it was taken.
