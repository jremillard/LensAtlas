# Zoom lens, 16 elements, 103 to 388 mm, f/4.6

- lens: US6101045A/embodiment-13
- source: US6101045A
- example: Embodiment 13, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 103 to 388
- f_number: 4.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 16 elements with
spherical surfaces only. The focal length is 103 to 388 mm at f/4.6. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d10 | d14 | d20 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 103 | 4.6 | not given | 6.892 | 59.925 | 5.914 | 25.709 | 49.81307 |
| 2 | 200 | 4.6 | not given | 49.392 | 27.488 | 38.351 | 17.516 | 58.006355 |
| 3 | 388 | 4.6 | not given | 79.188 | 11.93 | 53.909 | 0.8 | 74.725509 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 167.096 | 2.746 | 1.80518 / 25.43 | element 1 |
| 2 | 107.646 | 0.01 | 1.514 / 42.83 | element 2 |
| 3 | 107.646 | 7.24 | 1.48749 / 70.15 | element 3 |
| 4 | -361.42 | 0.2 | air |  |
| 5 | 112.509 | 4.983 | 1.48749 / 70.15 | element 4 |
| 6 | 442.521 | d6 | air |  |
| 7 | -132.645 | 1.423 | 1.805 / 40.97 | element 5 |
| 8 | 36.331 | 2.415 | air |  |
| 9 | 40.16 | 3.592 | 1.78472 / 25.7 | element 6 |
| 10 | 281.044 | d10 | air |  |
| 11 | -201.161 | 1.593 | 1.84666 / 23.89 | element 7 |
| 12 | 161.464 | 2.574 | air |  |
| 13 | 169.703 | 5.289 | 1.60729 / 49.34 | element 8 |
| 14 | -60.029 | d14 | air |  |
| 15 | 64.506 | 6.45 | 1.51728 / 69.43 | element 9 |
| 16 | -45.291 | 0.01 | 1.514 / 42.83 | element 10 |
| 17 | -45.291 | 1.361 | 1.8075 / 35.43 | element 11 |
| 18 | -95.231 | 0.2 | air |  |
| 19 | 44.562 | 1.5 | 1.48749 / 70.44 | element 12 |
| 20 | 113.719 | d20 | air |  |
| 21 | 104.733 | 1.169 | 1.781 / 44.55 | element 13 |
| 22 | 28.042 | 1.262 | air |  |
| 23 | 109.941 | 1.097 | 1.7725 / 49.77 | element 14 |
| 24 | 28.854 | 0.01 | 1.514 / 42.83 | element 15 |
| 25 | 28.854 | 3.197 | 1.7985 / 22.6 | element 16 |
| 26 | 62.97 | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 103 | mm | 0.412 | printed | lens table of Embodiment 13 in text.md |
| f_2 | focal length | position 2 | 200 | mm | 0.8 | printed | lens table of Embodiment 13 in text.md |
| f_3 | focal length | position 3 | 388 | mm | 1.55 | printed | lens table of Embodiment 13 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
