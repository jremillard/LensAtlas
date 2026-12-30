# Zoom lens, 13 elements, 102.5 to 390.3 mm, f/4.6 to 6.54

- lens: US5633759A/table-3
- source: US5633759A
- example: Table 3, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 102.5 to 390.3
- f_number: 4.6 to 6.54
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Co., Ltd. from the patent "Zoom lens system". It has 13 elements with
spherical surfaces only. The focal length is 102.5 to 390.3 mm at f/4.6 to 6.54. The table gives 3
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

| position | focal length | F-number | half field (deg) | d5 | d9 | d19 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 102.5 | 4.6 | not given | 4 | 58.602 | 30.41 | 37.276542 |
| 2 | 200.1 | 6.2 | not given | 43.258 | 30.789 | 18.966 | 66.49666 |
| 3 | 390.3 | 6.54 | not given | 88.212 | 3.801 | 0.999 | 102.376893 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 142.71 | 3.296 | 1.7495 / 35.04 | element 1 |
| 2 | 84.932 | 8.3 | 1.4931 / 83.58 | element 2 |
| 3 | -494.257 | 0.2 | air |  |
| 4 | 102.571 | 4.7 | 1.4931 / 83.58 | element 3 |
| 5 | 355.074 | d5 | air |  |
| 6 | -97.704 | 1.4 | 1.713 / 53.93 | element 4 |
| 7 | 60.846 | 5.167 | air |  |
| 8 | 79.186 | 2 | 1.7552 / 27.51 | element 5 |
| 9 | -1716.767 | d9 | air |  |
| 10 | 878.472 | 2.41 | 1.5168 / 64.2 | element 6 |
| 11 | -109.926 | 1.536 | air |  |
| 12 | -148.68 | 1.48 | 1.80741 / 31.59 | element 7 |
| 13 | 59.466 | 2.785 | air |  |
| 14 | 145.246 | 2.589 | 1.48749 / 70.44 | element 8 |
| 15 | -96.642 | 0.1 | air |  |
| 16 | 82.48 | 2.901 | 1.48749 / 70.44 | element 9 |
| 17 | -132.272 | 0.1 | air |  |
| 18 | 51.542 | 3.75 | 1.48749 / 70.44 | element 10 |
| 19 | -104.191 | d19 | air |  |
| 20 | 76.034 | 1.4 | 1.7545 / 51.57 | element 11 |
| 21 | 30.217 | 3.599 | air |  |
| 22 | -108.973 | 4.09 | 1.67339 / 29.25 | element 12 |
| 23 | -22.122 | 1.5 | 1.713 / 53.93 | element 13 |
| 24 | 480.277 | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 102.5 | mm | 0.41 | printed | lens table of Table 3 in text.md |
| f_2 | focal length | position 2 | 200.1 | mm | 0.8 | printed | lens table of Table 3 in text.md |
| f_3 | focal length | position 3 | 390.3 | mm | 1.56 | printed | lens table of Table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
