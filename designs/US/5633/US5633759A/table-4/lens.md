# Zoom lens, 12 elements, 102.6 to 391.1 mm, f/4.6 to 6.9

- lens: US5633759A/table-4
- source: US5633759A
- example: Table 4, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 102.6 to 391.1
- f_number: 4.6 to 6.9
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Co., Ltd. from the patent "Zoom lens system". It has 12 elements with
spherical surfaces only. The focal length is 102.6 to 391.1 mm at f/4.6 to 6.9. The table gives 3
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

| position | focal length | F-number | half field (deg) | d5 | d9 | d17 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 102.6 | 4.6 | not given | 4 | 52.349 | 31.682 | 37.027761 |
| 2 | 200.3 | 5.8 | not given | 40.951 | 27.963 | 19.117 | 70.061287 |
| 3 | 391.1 | 6.9 | not given | 83.231 | 3.801 | 0.999 | 111.442762 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 188.993 | 2.5 | 1.85 / 40.04 | element 1 |
| 2 | 88.006 | 8 | 1.4931 / 83.58 | element 2 |
| 3 | -210.439 | 0.2 | air |  |
| 4 | 79.791 | 4.6 | 1.48749 / 70.44 | element 3 |
| 5 | 276.324 | d5 | air |  |
| 6 | -84.282 | 1.4 | 1.713 / 53.93 | element 4 |
| 7 | 65.658 | 4.35 | air |  |
| 8 | 86.94 | 2.4 | 1.7552 / 27.51 | element 5 |
| 9 | -352.847 | d9 | air |  |
| 10 | -554.394 | 1.5 | 1.84666 / 23.83 | element 6 |
| 11 | 48.833 | 2.7 | air |  |
| 12 | 256.48 | 3 | 1.5927 / 35.45 | element 7 |
| 13 | -81.803 | 1.4 | air |  |
| 14 | 80.485 | 2.4 | 1.5168 / 64.2 | element 8 |
| 15 | -253.109 | 0.1 | air |  |
| 16 | 50.413 | 4.5 | 1.48749 / 70.44 | element 9 |
| 17 | -60.077 | d17 | air |  |
| 18 | 195.848 | 1.2 | 1.7545 / 51.57 | element 10 |
| 19 | 33.636 | 3.3 | air |  |
| 20 | -222.323 | 3.2 | 1.67339 / 29.25 | element 11 |
| 21 | -26.697 | 1.2 | 1.6968 / 56.47 | element 12 |
| 22 | 429.991 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 102.6 | mm | 0.41 | printed | lens table of Table 4 in text.md |
| f_2 | focal length | position 2 | 200.3 | mm | 0.801 | printed | lens table of Table 4 in text.md |
| f_3 | focal length | position 3 | 391.1 | mm | 1.56 | printed | lens table of Table 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
