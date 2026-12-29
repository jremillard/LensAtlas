# Zoom lens, 15 elements, 102.49 to 390 mm, f/4.6 to 6.9

- lens: US6101045A/embodiment-7
- source: US6101045A
- example: Embodiment 7, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 102.49 to 390
- f_number: 4.6 to 6.9
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 15 elements with
spherical surfaces only. The focal length is 102.49 to 390 mm at f/4.6 to 6.9. The table gives 3
positions.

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

| position | focal length | F-number | half field (deg) | d10 | d14 | d22 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 102.49 | 4.6 | not given | 2 | 50.186 | 31.312 | 35.984766 |
| 2 | 200 | 5.8 | not given | 38.139 | 26.566 | 18.794 | 68.11745 |
| 3 | 390 | 6.9 | not given | 78.698 | 3.801 | 0.999 | 107.477364 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 305.15 | 2.5 | 1.7495 / 35.17 | element 1 |
| 2 | 113.747 | 0.1 | air |  |
| 3 | 113.747 | 8 | 1.4952 / 79.74 | element 2 |
| 4 | -201.331 | 0.2 | air |  |
| 5 | 97.28 | 7 | 1.48749 / 70.44 | element 3 |
| 6 | -241.963 | 2 | 1.66446 / 35.84 | element 4 |
| 7 | -912.542 | 3 | air |  |
| 8 | -175.089 | 5 | 1.7569 / 31.79 | element 5 |
| 9 | -105 | 1.926 | 1.705 / 54.86 | element 6 |
| 10 | -210.949 | d10 | air |  |
| 11 | -84.155 | 1.4 | 1.6968 / 56.47 | element 7 |
| 12 | 66.744 | 4.35 | air |  |
| 13 | 89.458 | 2.4 | 1.7552 / 27.51 | element 8 |
| 14 | -405.569 | d14 | air |  |
| 15 | -102.412 | 1.5 | 1.84666 / 23.83 | element 9 |
| 16 | 52.264 | 2.7 | air |  |
| 17 | 396.646 | 3 | 1.5927 / 35.45 | element 10 |
| 18 | -58.865 | 1.4 | air |  |
| 19 | 93.421 | 2.4 | 1.54072 / 47.2 | element 11 |
| 20 | -121.347 | 0.1 | air |  |
| 21 | 49.68 | 4.5 | 1.48749 / 70.44 | element 12 |
| 22 | -56.036 | d22 | air |  |
| 23 | 166.429 | 1.2 | 1.7545 / 51.57 | element 13 |
| 24 | 31.241 | 3.3 | air |  |
| 25 | -222.323 | 3.2 | 1.67339 / 29.25 | element 14 |
| 26 | -28.701 | 1.2 | 1.6968 / 56.47 | element 15 |
| 27 | 929.092 | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 102.49 | mm | 0.41 | printed | lens table of Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 200 | mm | 0.8 | printed | lens table of Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 390 | mm | 1.56 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
