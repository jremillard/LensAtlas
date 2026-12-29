# Zoom lens, 12 elements, 72.43 to 202.65 mm, f/3.71 to 4.6

- lens: US4815829A/embodiment-8
- source: US4815829A
- example: Embodiment 8, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.43 to 202.65
- f_number: 3.71 to 4.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Telephoto zoom lens system". It has 12
elements with spherical surfaces only. The focal length is 72.43 to 202.65 mm at f/3.71 to 4.6. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 11. No expected value depends on it.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d10 | d21 |
|---|---|---|---|---|---|---|
| 1 | 72.43 | 3.71 | not given | 1.88 | 27.07 | 48.289187 |
| 2 | 121.24 | not given | not given | 31.65 | 16.13 | 51.731002 |
| 3 | 202.65 | 4.6 | not given | 45.29 | 1.73 | 64.669897 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 81.035 | 2.8 | 1.7495 / 35.27 | element 1 |
| 2 | 43.482 | 11.3 | 1.603 / 65.48 | element 2 |
| 3 | -325.457 | d3 | air |  |
| 4 | -173.865 | 1.94 | 1.8061 / 40.95 | element 3 |
| 5 | 90.58 | 3.42 | air |  |
| 6 | -70.018 | 1.69 | 1.6968 / 55.52 | element 4 |
| 7 | 57.59 | 1.404 | air |  |
| 8 | 54.869 | 4.98 | 1.80518 / 25.43 | element 5 |
| 9 | -96.741 | 1.99 | 1.7725 / 49.66 | element 6 |
| 10 | 120.298 | d10 | air |  |
| 11 | 137.585 | 3.89 | 1.72 / 50.25 | element 7 |
| 12 | -108.709 | 0.1 | air |  |
| 13 | 72.702 | 7.4 | 1.53113 / 62.44 | element 8 |
| 14 | -53.859 | 1.85 | 1.80518 / 25.43 | element 9 |
| 15 | 299.247 | 0.29 | air |  |
| 16 | 31.521 | 5.06 | 1.51633 / 64.15 | element 10 |
| 17 | 88.374 | 28.94 | air |  |
| 18 | 63.852 | 6.81 | 1.59551 / 39.21 | element 11 |
| 19 | -123.29 | 4.913 | air |  |
| 20 | -24.866 | 1.65 | 1.7725 / 49.66 | element 12 |
| 21 | -85.786 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.43 | mm | 0.29 | printed | lens table of Embodiment 8 in text.md |
| f_2 | focal length | position 2 | 121.24 | mm | 0.485 | printed | lens table of Embodiment 8 in text.md |
| f_3 | focal length | position 3 | 202.65 | mm | 0.811 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is in the third lens group, which begins with surface 11.
- The numbers are those of claim 14, which repeats Embodiment 8.
