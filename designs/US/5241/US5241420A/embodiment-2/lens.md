# Zoom lens, 17 elements, 36.13 to 131.5 mm, f/4.6 to 5.8

- lens: US5241420A/embodiment-2
- source: US5241420A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.13 to 131.5
- f_number: 4.6 to 5.8
- half_field_deg: 30.9 to 9.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 17 elements with
spherical surfaces only. The focal length is 36.13 to 131.5 mm at f/4.6 to 5.8, with a half field of
30.9 to 9.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d21 | d29 | d33 |
|---|---|---|---|---|---|---|---|---|
| 1 | 36.13 | 4.6 | 30.9 | 0.9 | 17.5 | 9.448 | 5.798 | 38.0736 |
| 2 | 68.93 | not given | not given | 12.948 | 8.784 | 4.547 | 19.354 | 38.122571 |
| 3 | 131.5 | 5.8 | 9.3 | 23.897 | 1.2 | 0.7 | 30.6 | 38.122304 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 84.2365 | 1.94 | 1.80518 / 25.43 | element 1 |
| 2 | 47.003 | 5.6 | 1.60311 / 60.7 | element 2 |
| 3 | -454.5803 | 0.15 | air |  |
| 4 | 30.5231 | 4.3 | 1.497 / 81.61 | element 3 |
| 5 | 54.2094 | d5 | air |  |
| 6 | 60.373 | 1.1 | 1.834 / 37.16 | element 4 |
| 7 | 15.8032 | 4.65 | air |  |
| 8 | -70.4976 | 0.95 | 1.762 / 40.1 | element 5 |
| 9 | 45.7727 | 0.13 | air |  |
| 10 | 26.9711 | 2.9 | 1.84666 / 23.88 | element 6 |
| 11 | -102.1689 | 1.682 | air |  |
| 12 | -31.2134 | 0.95 | 1.83481 / 42.72 | element 7 |
| 13 | 26.8934 | 2.1 | 1.80518 / 25.43 | element 8 |
| 14 | 556.1993 | d14 | air |  |
| 15 | infinity | 1.1 | air | stop |
| 16 | 58.6648 | 2.38 | 1.7432 / 49.31 | element 9 |
| 17 | -62.501 | 0.15 | air |  |
| 18 | 26.2428 | 2.48 | 1.48749 / 70.2 | element 10 |
| 19 | -690.2536 | 0.545 | air |  |
| 20 | -53.1483 | 1.21 | 1.80518 / 25.43 | element 11 |
| 21 | 145.6139 | d21 | air |  |
| 22 | 73.8675 | 2.46 | 1.58921 / 41.08 | element 12 |
| 23 | -71.981 | 0.55 | air |  |
| 24 | 38.0904 | 2 | 1.80518 / 25.43 | element 13 |
| 25 | 19.1097 | 2.1 | air |  |
| 26 | 69.7929 | 2.32 | 1.48749 / 70.2 | element 14 |
| 27 | -72.5331 | 0.15 | air |  |
| 28 | 17.6935 | 2.64 | 1.7552 / 27.51 | element 15 |
| 29 | 18.2941 | d29 | air |  |
| 30 | -1203.303 | 3.75 | 1.56637 / 42.91 | element 16 |
| 31 | -33.3279 | 1.15 | air |  |
| 32 | -28.6517 | 1.43 | 1.8061 / 40.95 | element 17 |
| 33 | -93.0031 | d33 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.13 | mm | 0.145 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 68.93 | mm | 0.276 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 131.5 | mm | 0.526 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
