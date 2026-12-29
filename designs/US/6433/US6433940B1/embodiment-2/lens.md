# Zoom lens, 11 elements, 39.319 to 154.54 mm, f/4.96 to 12.48

- lens: US6433940B1/embodiment-2
- source: US6433940B1
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.319 to 154.54
- f_number: 4.96 to 12.48
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom optical system". It has 11 elements
and 2 aspheric surfaces. The focal length is 39.319 to 154.54 mm at f/4.96 to 12.48. The table gives
3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d13 | d20 |
|---|---|---|---|---|---|---|
| 1 | 39.31941 | 4.96 | not given | 3.70124 | 12.41552 | 8.287 |
| 2 | 80.13127 | 8.1 | not given | 12.2128 | 5.84453 | 31.19222 |
| 3 | 154.53982 | 12.48 | not given | 19.0813 | 1.6761 | 68.64026 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -36.4493 | 1.2 | 1.84666 / 23.78 | element 1 |
| 2 | -55.5727 | 0.2 | air |  |
| 3 | 25.3519 | 2.4287 | 1.497 / 81.54 | element 2 |
| 4 | -133.6935 | d4 | air |  |
| 5 | infinity | 1.55 | air | stop |
| 6 | -17.4506 | 1 | 1.7725 / 49.6 | element 3 |
| 7 | 8.8387 | 3.2826 | 1.69895 / 30.13 | element 4 |
| 8 | -82.2223 | 0.2 | air |  |
| 9 | 28.109 | 3.3851 | 1.58913 / 61.28 | element 5 |
| 10 | -19.8676 | 0.7812 | air | asphere |
| 11 | -26.8571 | 1 | 1.80518 / 25.42 | element 6 |
| 12 | 26.8571 | 3.5757 | 1.6968 / 55.53 | element 7 |
| 13 | -14.8017 | d13 | air |  |
| 14 | -38.032 | 0.25 | 1.5254 / 51.76 | element 8, asphere |
| 15 | -47.6271 | 1.3 | 1.7725 / 49.6 | element 9 |
| 16 | 47.6271 | 0.1 | air |  |
| 17 | 33.318 | 3.5723 | 1.80518 / 25.42 | element 10 |
| 18 | -162.7512 | 4.5439 | air |  |
| 19 | -14.2928 | 1.5 | 1.6968 / 55.53 | element 11 |
| 20 | -392.1561 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0.0893 | 7.6179E-05 | 4.3848E-08 | 1.241E-08 | -4.9402E-10 |
| 14 | -6.4971 | 3.3365E-05 | 7.5545E-09 | 1.2787E-10 | 1.0155E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.31941 | mm | 0.157 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 80.13127 | mm | 0.321 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 154.53982 | mm | 0.618 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
