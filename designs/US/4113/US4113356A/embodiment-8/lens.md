# Zoom lens, 19 elements, 16 to 192 mm

- lens: US4113356A/embodiment-8
- source: US4113356A
- example: Embodiment 8, in text.md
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
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d16 | d19 | d34 |
|---|---|---|---|---|---|---|---|
| 1 | 16 | not given | not given | 1.83 | 67.7 | 2.09 | 36.62873 |
| 2 | 55.43 | not given | not given | 44.55 | 14.17 | 12.9 | 36.624952 |
| 3 | 192 | not given | not given | 65.33 | 4.19 | 2.09 | 36.642365 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 198.376 | 12 | 1.48749 / 70.15 | element 1 |
| 2 | -287.314 | 0.2 | air |  |
| 3 | 147.755 | 10.5 | 1.48749 / 70.15 | element 2 |
| 4 | -1063.576 | 3.5 | air |  |
| 5 | -282.101 | 3.5 | 1.78472 / 25.71 | element 3 |
| 6 | 427.025 | 0.2 | air |  |
| 7 | 91.68 | 13 | 1.48749 / 70.15 | element 4 |
| 8 | -3639.316 | d8 | air |  |
| 9 | -125.825 | 3.5 | 1.7725 / 49.6 | element 5 |
| 10 | -71.164 | 1.5 | 1.63854 / 55.38 | element 6 |
| 11 | 37.679 | 3 | air |  |
| 12 | 258.079 | 1 | 1.63854 / 55.38 | element 7 |
| 13 | 28.396 | 5.5 | air |  |
| 14 | -75.138 | 1 | 1.51633 / 64.15 | element 8 |
| 15 | 24.01 | 4 | 1.78472 / 25.71 | element 9 |
| 16 | 88.891 | d16 | air |  |
| 17 | -36.025 | 1.1 | 1.51823 / 58.96 | element 10 |
| 18 | 29.786 | 2.8 | 1.54072 / 47.2 | element 11 |
| 19 | -930.498 | d19 | air |  |
| 20 | 238.319 | 3.2 | 1.48749 / 70.15 | element 12 |
| 21 | -50.267 | 0.2 | air |  |
| 22 | 79.743 | 2.8 | 1.48749 / 70.15 | element 13 |
| 23 | -247.922 | 2.306 | air |  |
| 24 | 88.429 | 3 | 1.47069 / 67.39 | element 14 |
| 25 | -1561.103 | 0.4 | air |  |
| 26 | 33.434 | 3 | 1.47069 / 67.39 | element 15 |
| 27 | -54.093 | 2 | 1.8061 / 40.92 | element 16 |
| 28 | 133.818 | 24 | air |  |
| 29 | 85.928 | 2 | 1.80518 / 25.43 | element 17 |
| 30 | 32.968 | 3 | air |  |
| 31 | 151.108 | 6 | 1.47069 / 67.39 | element 18 |
| 32 | -43.475 | 0.3 | air |  |
| 33 | 33.261 | 6 | 1.47069 / 67.39 | element 19 |
| 34 | -2969.684 | d34 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16 | mm | 0.064 | printed | lens table of Embodiment 8 in text.md |
| f_2 | focal length | position 2 | 55.43 | mm | 0.222 | printed | lens table of Embodiment 8 in text.md |
| f_3 | focal length | position 3 | 192 | mm | 0.768 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent calls the variable spaces behind surfaces 16 and 19 d15 and d18.
