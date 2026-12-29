# Zoom lens, 19 elements, 16 to 192 mm

- lens: US4113356A/embodiment-3
- source: US4113356A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16 to 192
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system with high zooming ratio".
It has 19 elements with spherical surfaces only. The focal length is 16 to 192 mm. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d16 | d19 | d34 |
|---|---|---|---|---|---|---|---|
| 1 | 16 | not given | not given | 0.23 | 72.79 | 1.82 | 24.99885 |
| 2 | 55.43 | not given | not given | 44.28 | 17.48 | 13.09 | 25.015424 |
| 3 | 192 | not given | not given | 65.96 | 7.07 | 1.82 | 25.088081 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 114.335 | 12 | 1.60311 / 60.7 | element 1 |
| 2 | 736.861 | 0.2 | air |  |
| 3 | 196.827 | 3 | 1.80518 / 25.43 | element 2 |
| 4 | 83.472 | 3.5 | air |  |
| 5 | 106.493 | 12 | 1.60311 / 60.7 | element 3 |
| 6 | 570.408 | 0.2 | air |  |
| 7 | 96.66 | 10.2 | 1.60311 / 60.7 | element 4 |
| 8 | 430.98 | d8 | air |  |
| 9 | 204.944 | 6.2 | 1.80518 / 25.43 | element 5 |
| 10 | -71.74 | 1.5 | 1.6516 / 58.67 | element 6 |
| 11 | 36.157 | 5 | air |  |
| 12 | -148.933 | 2.5 | 1.80518 / 25.43 | element 7 |
| 13 | -60.792 | 1.2 | 1.6516 / 58.67 | element 8 |
| 14 | 59.571 | 4.5 | air |  |
| 15 | -33.54 | 1.2 | 1.62041 / 60.27 | element 9 |
| 16 | infinity | d16 | air |  |
| 17 | -38.929 | 0.8 | 1.55963 / 61.14 | element 10 |
| 18 | 39.004 | 2.4 | 1.54814 / 45.78 | element 11 |
| 19 | -302.206 | d19 | air |  |
| 20 | 165.358 | 2.8 | 1.51633 / 64.15 | element 12 |
| 21 | -65.321 | 0.2 | air |  |
| 22 | 75.611 | 2.5 | 1.51633 / 64.15 | element 13 |
| 23 | -247.013 | 0.419 | air |  |
| 24 | 217.139 | 2.5 | 1.51633 / 64.15 | element 14 |
| 25 | -386.134 | 0.2 | air |  |
| 26 | 26.829 | 13 | 1.51454 / 54.69 | element 15 |
| 27 | -27.152 | 1.8 | 1.7552 / 27.51 | element 16 |
| 28 | -124.632 | 10.8 | air |  |
| 29 | 93.905 | 1.8 | 1.7552 / 27.51 | element 17 |
| 30 | 16.829 | 9.5 | air |  |
| 31 | 69.605 | 3 | 1.54814 / 45.78 | element 18 |
| 32 | -346.516 | 0.2 | air |  |
| 33 | 28.706 | 5 | 1.54814 / 45.78 | element 19 |
| 34 | -87.603 | d34 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16 | mm | 0.5 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 55.43 | mm | 0.222 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 192 | mm | 0.768 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The patent prints the third focal length of the table of spaces as 19.2, a misprint for 192.
