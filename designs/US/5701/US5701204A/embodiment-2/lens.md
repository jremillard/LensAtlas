# Zoom lens, 13 elements, 102.5 to 390 mm, f/4.6 to 6.9

- lens: US5701204A/embodiment-2
- source: US5701204A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 102.5 to 390
- f_number: 4.6 to 6.9
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 13 elements with
spherical surfaces only. The focal length is 102.5 to 390 mm at f/4.6 to 6.9. The table gives 3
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

| position | focal length | F-number | half field (deg) | d6 | d10 | d18 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 102.5 | 4.6 | not given | 4 | 63.3 | 32.868 | 45.492327 |
| 2 | 200 | 5.8 | not given | 45.894 | 35.005 | 19.269 | 85.381082 |
| 3 | 390 | 6.9 | not given | 95.368 | 3.801 | 0.999 | 131.650742 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 124.624 | 2.607 | 1.85 / 40.04 | element 1 |
| 2 | 81.092 | 0.1 | air |  |
| 3 | 81.092 | 8 | 1.4931 / 83.58 | element 2 |
| 4 | -2306.804 | 0.2 | air |  |
| 5 | 130.98 | 4.736 | 1.48749 / 70.44 | element 3 |
| 6 | 1509.547 | d6 | air |  |
| 7 | -236.683 | 1.464 | 1.744 / 44.93 | element 4 |
| 8 | 38.455 | 4.526 | air |  |
| 9 | 44.889 | 3.014 | 1.7552 / 27.51 | element 5 |
| 10 | 328.184 | d10 | air |  |
| 11 | -38.836 | 1.594 | 1.84666 / 23.83 | element 6 |
| 12 | 178.337 | 2.7 | air |  |
| 13 | -364.086 | 3.503 | 1.5927 / 35.45 | element 7 |
| 14 | -38.572 | 1.461 | air |  |
| 15 | 238.824 | 4.512 | 1.51823 / 58.96 | element 8 |
| 16 | -42.631 | 0.1 | air |  |
| 17 | 48.402 | 4.62 | 1.48749 / 70.44 | element 9 |
| 18 | -1238.911 | d18 | air |  |
| 19 | 64.228 | 1.2 | 1.7545 / 51.57 | element 10 |
| 20 | 33.864 | 3.974 | air |  |
| 21 | -115.912 | 3.225 | 1.67339 / 29.25 | element 11 |
| 22 | -30.12 | 0.01 | 1.514 / 42.83 | element 12 |
| 23 | -30.12 | 1.224 | 1.6968 / 56.47 | element 13 |
| 24 | 422.978 | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 102.5 | mm | 0.41 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 200 | mm | 0.8 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 390 | mm | 1.56 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
