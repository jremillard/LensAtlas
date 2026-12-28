# Zoom lens, 22 elements, 51.497 to 145.41 mm, f/2.89

- lens: US9411138B2/embodiment-1
- source: US9411138B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 22
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 51.497 to 145.41
- f_number: 2.89
- half_field_deg: 8 to 2.76
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Samsung Electronics Co., Ltd. from the patent "Telephoto zoom lens system and
electronic apparatus including the same". It has 22 elements with spherical surfaces only. The focal
length is 51.497 to 145.41 mm at f/2.89, with a half field of 8 to 2.76 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 21.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d13 | d15 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 51.497 | 2.89 | 7.995 | 2.256913 | 6.345383 | 18.108398 | 23.644306 |
| 2 | 75.598 | 2.89 | 5.385 | 17.177705 | 7.014698 | 14.265386 | 11.897212 |
| 3 | 145.41 | 2.89 | 2.76 | 32.098497 | 12.305472 | 3.603668 | 2.347364 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 112.733 | 1.78 | 1.71736 / 29.5 | element 1 |
| 2 | 52.989 | 7.59 | 1.497 / 81.61 | element 2 |
| 3 | 222.246 | 0.1 | air |  |
| 4 | 73.725 | 6 | 1.497 / 81.61 | element 3 |
| 5 | 333.378 | 0.1 | air |  |
| 6 | 75.334 | 6.23 | 1.497 / 81.61 | element 4 |
| 7 | 9864.61 | d7 | air |  |
| 8 | -531.978 | 4.67 | 1.90366 / 31.31 | element 5 |
| 9 | -43.272 | 1.5 | 1.7433 / 49.22 | element 6 |
| 10 | 49.089 | 3.001 | air |  |
| 11 | -112.269 | 0.82 | 1.7725 / 49.62 | element 7 |
| 12 | 26.284 | 4.76 | 1.84666 / 23.78 | element 8 |
| 13 | 313.408 | d13 | air |  |
| 14 | -40.499 | 1 | 1.7725 / 49.62 | element 9 |
| 15 | 136.53 | d15 | air |  |
| 16 | -932.828 | 3.21 | 1.7725 / 49.62 | element 10 |
| 17 | -68.569 | 0.1 | air |  |
| 18 | 83.254 | 7.24 | 1.63854 / 55.45 | element 11 |
| 19 | -35.194 | 1 | 1.84666 / 23.78 | element 12 |
| 20 | -133.659 | d20 | air |  |
| 21 | infinity | 0.65 | air | stop |
| 22 | 40.626 | 4.56 | 1.497 / 81.61 | element 13 |
| 23 | -155.23 | 0.1 | air |  |
| 24 | 35.283 | 2.59 | 1.7725 / 49.62 | element 14 |
| 25 | 42.485 | 10.505 | air |  |
| 26 | 96.288 | 3.93 | 1.80518 / 25.46 | element 15 |
| 27 | -38.516 | 0.8 | 1.6398 / 34.57 | element 16 |
| 28 | 66.551 | 3 | air |  |
| 29 | -79.947 | 0.8 | 1.70154 / 41.15 | element 17 |
| 30 | 30.4 | 2.249 | air |  |
| 31 | 55.309 | 2.92 | 1.54814 / 45.82 | element 18 |
| 32 | -110.948 | 0.1 | air |  |
| 33 | 83.313 | 4.27 | 1.497 / 81.61 | element 19 |
| 34 | -21.47 | 1 | 1.84666 / 23.78 | element 20 |
| 35 | -470.282 | 7.799 | air |  |
| 36 | 56.262 | 4.08 | 1.84666 / 23.78 | element 21 |
| 37 | -57.712 | 0.57 | air |  |
| 38 | -44.037 | 1.28 | 1.7725 / 49.62 | element 22 |
| 39 | 500 | 25.341 | air |  |
| 40 | infinity | 2 | 1.5168 / 64.2 |  |
| 41 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 51.497 | mm | 0.206 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 75.598 | mm | 0.302 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 145.41 | mm | 0.582 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
