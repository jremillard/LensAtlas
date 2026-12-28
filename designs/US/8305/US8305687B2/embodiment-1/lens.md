# Zoom lens, 18 elements, 72.1 to 203.6 mm, f/2.9

- lens: US8305687B2/embodiment-1
- source: US8305687B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 72.1 to 203.6
- f_number: 2.9
- half_field_deg: 17.18 to 5.89
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Samsung Electronics Co., Ltd. from the patent "Telephoto zoom lens". It has 18
elements with spherical surfaces only. The focal length is 72.1 to 203.6 mm at f/2.9, with a half
field of 17.18 to 5.89 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 22.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d9 | d16 | d21 | d31 |
|---|---|---|---|---|---|---|---|
| 1 | 72.1 | 2.9 | 17.18 | 2.52 | 41.032 | 11.101 | 55.709 |
| 2 | 203.6 | 2.9 | 5.89 | 40.387 | 2.193 | 12.074 | 55.576 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 166.159 | 2.2 | 1.83481 / 42.7 | element 1 |
| 2 | 76.1 | 10 | 1.48749 / 70.4 | element 2 |
| 3 | 536.464 | 0.1 | air |  |
| 4 | 75.213 | 7.5 | 1.497 / 81.6 | element 3 |
| 5 | 196.258 | 14.16 | air |  |
| 6 | 79.852 | 2.5 | 1.7552 / 27.5 | element 4 |
| 7 | 60.168 | 1.504 | air |  |
| 8 | 70.364 | 9.63 | 1.56883 / 56 | element 5 |
| 9 | infinity | d9 | air |  |
| 10 | infinity | 1.9 | 1.7552 / 27.5 | element 6 |
| 11 | 34.203 | 5.977 | air |  |
| 12 | -118.471 | 1.8 | 1.48749 / 70.4 | element 7 |
| 13 | 37.723 | 7 | 1.92286 / 20.9 | element 8 |
| 14 | infinity | 2.322 | air |  |
| 15 | -66.898 | 1.9 | 1.8061 / 40.7 | element 9 |
| 16 | infinity | d16 | air |  |
| 17 | -453.178 | 5 | 1.497 / 81.6 | element 10 |
| 18 | -100.675 | 0.2 | air |  |
| 19 | 119.119 | 8 | 1.48749 / 70.4 | element 11 |
| 20 | -49.011 | 2 | 1.7495 / 35 | element 12 |
| 21 | -103.52 | d21 | air |  |
| 22 | infinity | 1 | air | stop in the patent, stop |
| 23 | 47.456 | 2 | 1.80518 / 25.5 | element 13 |
| 24 | 24.773 | 9.5 | 1.6968 / 55.5 | element 14 |
| 25 | 81.283 | 11.05 | air |  |
| 26 | 56.143 | 12.93 | 1.84666 / 23.8 | element 15 |
| 27 | -37.436 | 3 | 1.72342 / 38 | element 16 |
| 28 | 34.261 | 10.463 | air |  |
| 29 | 64.857 | 9 | 1.48749 / 70.4 | element 17 |
| 30 | -28.132 | 2.2 | 1.84666 / 23.8 | element 18 |
| 31 | -95.253 | d31 | air |  |
| 32 | infinity | 3 | 1.51872 / 64.2 |  |
| 33 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.1 | mm | 0.288 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 203.6 | mm | 0.814 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: positions,
  thicknesses.
- Zoom lens; the wide-angle and telephoto positions are given (the intermediate position has no
  printed focal length). The F-number is printed as '9 ~ 2.9', a misprint of 2.9 ~ 2.9.
