# Zoom lens, 10 elements, 28.8 to 68 mm, f/4 to 4.5

- lens: US4726666A/embodiment-9
- source: US4726666A
- example: Embodiment 9, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 68
- f_number: 4 to 4.5
- half_field_deg: 38 to 17.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konishiroku Photo Industry Co., Ltd. from the patent "Two-group zoom lens". It has 10
elements and 2 aspheric surfaces. The focal length is 28.8 to 68 mm at f/4 to 4.5, with a half field
of 38 to 17.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d20 |
|---|---|---|---|---|---|
| 1 | 28.8 | 4 | 38 | 36.86 | 36.102854 |
| 2 | 44.42 | not given | not given | 15 | 47.59158 |
| 3 | 68 | 4.5 | 17.5 | 1 | 64.953765 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 59.102 | 4.3 | 1.61272 / 58.7 | element 1 |
| 2 | 264.644 | 0.2 | air |  |
| 3 | 110.995 | 1.8 | 1.834 / 37.2 | element 2 |
| 4 | 23.387 | 6.6 | air |  |
| 5 | 472.72 | 1.4 | 1.6968 / 55.5 | element 3 |
| 6 | 32.934 | 5 | air |  |
| 7 | 34.607 | 4.1 | 1.80518 / 25.4 | element 4 |
| 8 | 104.307 | d8 | air |  |
| 9 | 32.633 | 3.2 | 1.62299 / 58.2 | element 5 |
| 10 | 347.297 | 2.3 | air |  |
| 11 | 24.68 | 3.6 | 1.60311 / 60.7 | element 6 |
| 12 | 43.893 | 0.2 | air |  |
| 13 | 20.309 | 3.6 | 1.60311 / 60.7 | element 7 |
| 14 | 28.551 | 1.2 | air |  |
| 15 | 136.311 | 5 | 1.84666 / 23.8 | element 8 |
| 16 | 15.805 | 2.7 | air |  |
| 17 | 24.914 | 3.8 | 1.60342 / 38 | element 9, asphere |
| 18 | -45.166 | 0.6 | air | asphere |
| 19 | -921.43 | 1.5 | 1.834 / 37.2 | element 10 |
| 20 | 100.298 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 17 | 1.36065 | -2.51981E-06 | 6.45457E-08 | 1.05605E-09 | 2.116E-11 | -1.68622E-14 |
| 18 | -1.89215 | 2.342E-05 | 1.49316E-07 | 5.00217E-11 | 4.98722E-11 | -1.84178E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | lens table of Embodiment 9 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 36.1 | mm | 0.144 | printed | lens table of Embodiment 9 in text.md |
| f_2 | focal length | position 2 | 44.42 | mm | 0.178 | printed | lens table of Embodiment 9 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 47.58 | mm | 0.19 | printed | lens table of Embodiment 9 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | lens table of Embodiment 9 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 64.95 | mm | 0.26 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Position 2: the patent prints 47.58 as the variable space and 15.00 as the back focus. They are
  exchanged.
