# Zoom lens, 13 elements, 102.5 to 390 mm, f/4.6 to 6.9

- lens: US5659428A/table-2
- source: US5659428A
- example: Table 2, in text.md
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

A zoom lens by Minolta Co. Ltd. from the patent "Zoom lens system". It has 13 elements with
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
| 1 | 102.5 | 4.6 | not given | 4 | 52.632 | 30.375 | 39.465761 |
| 2 | 300 | 5.8 | not given | 65.5 | 12.659 | 8.848 | 95.766082 |
| 3 | 390 | 6.9 | not given | 82.207 | 3.801 | 0.999 | 112.474874 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 130.023 | 2.504 | 1.85 / 40.04 | element 1 |
| 2 | 75.029 | 0.1 | air |  |
| 3 | 75.029 | 8.008 | 1.4931 / 83.58 | element 2 |
| 4 | -224.26 | 0.2 | air |  |
| 5 | 73.713 | 4.597 | 1.48749 / 70.44 | element 3 |
| 6 | 139.197 | d6 | air |  |
| 7 | -94.599 | 1.401 | 1.744 / 44.93 | element 4 |
| 8 | 44.699 | 4.361 | air |  |
| 9 | 51.142 | 2.399 | 1.7552 / 27.51 | element 5 |
| 10 | -1371.384 | d10 | air |  |
| 11 | -733.945 | 1.498 | 1.84666 / 23.83 | element 6 |
| 12 | 43.963 | 2.7 | air |  |
| 13 | 319.419 | 3.006 | 1.5927 / 35.45 | element 7 |
| 14 | -80.974 | 1.408 | air |  |
| 15 | 75.821 | 2.403 | 1.51823 / 58.96 | element 8 |
| 16 | -226.29 | 0.1 | air |  |
| 17 | 46.868 | 4.497 | 1.48749 / 70.44 | element 9 |
| 18 | -56.861 | d18 | air |  |
| 19 | 196.053 | 1.194 | 1.7545 / 51.57 | element 10 |
| 20 | 33.838 | 3.309 | air |  |
| 21 | -222.323 | 3.205 | 1.67339 / 29.25 | element 11 |
| 22 | -28.596 | 0.01 | 1.514 / 42.83 | element 12 |
| 23 | -28.596 | 1.203 | 1.6968 / 56.47 | element 13 |
| 24 | 422.978 | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 102.5 | mm | 0.41 | printed | lens table of Table 2 in text.md |
| f_2 | focal length | position 2 | 300 | mm | 1.2 | printed | lens table of Table 2 in text.md |
| f_3 | focal length | position 3 | 390 | mm | 1.56 | printed | lens table of Table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
