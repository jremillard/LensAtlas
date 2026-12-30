# Zoom lens, 12 elements, 102.6 to 391.4 mm, f/4.6 to 6.9

- lens: US5633759A/table-5
- source: US5633759A
- example: Table 5, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 102.6 to 391.4
- f_number: 4.6 to 6.9
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Co., Ltd. from the patent "Zoom lens system". It has 12 elements with
spherical surfaces only. The focal length is 102.6 to 391.4 mm at f/4.6 to 6.9. The table gives 3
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
| 1 | 102.6 | 4.6 | not given | 3.8 | 49.121 | 27.638 | 37.157188 |
| 2 | 200.3 | 6.8 | not given | 38.346 | 25.332 | 16.88 | 66.600941 |
| 3 | 391.4 | 6.9 | not given | 75.758 | 3.801 | 0.999 | 104.358686 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 169.174 | 2.5 | 1.85 / 40.04 | element 1 |
| 2 | 80.693 | 7.8 | 1.4931 / 83.58 | element 2 |
| 3 | -272.468 | 0.2 | air |  |
| 4 | 76.426 | 5.7 | 1.48749 / 70.44 | element 3 |
| 5 | 553.897 | d5 | air |  |
| 6 | -90.962 | 1.4 | 1.8042 / 46.5 | element 4 |
| 7 | 47.05 | 3.4 | air |  |
| 8 | 53.036 | 2.7 | 1.74 / 28.26 | element 5 |
| 9 | -297.497 | d9 | air |  |
| 10 | -246.833 | 1.5 | 1.84666 / 23.83 | element 6 |
| 11 | 45.971 | 2.7 | air |  |
| 12 | 170.154 | 2.7 | 1.5927 / 35.45 | element 7 |
| 13 | -75.384 | 1.4 | air |  |
| 14 | 80.001 | 2.7 | 1.5168 / 64.2 | element 8 |
| 15 | -141.281 | 0.1 | air |  |
| 16 | 46.799 | 4.5 | 1.48749 / 70.44 | element 9 |
| 17 | -58.861 | d17 | air |  |
| 18 | 198.793 | 1.2 | 1.8042 / 46.5 | element 10 |
| 19 | 31.12 | 3.3 | air |  |
| 20 | -222.323 | 4.3 | 1.67339 / 29.25 | element 11 |
| 21 | -21.349 | 1.2 | 1.6968 / 56.47 | element 12 |
| 22 | 298.186 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 102.6 | mm | 0.41 | printed | lens table of Table 5 in text.md |
| f_2 | focal length | position 2 | 200.3 | mm | 0.801 | printed | lens table of Table 5 in text.md |
| f_3 | focal length | position 3 | 391.4 | mm | 1.57 | printed | lens table of Table 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
