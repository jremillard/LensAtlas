# Zoom lens, 6 elements, 28.7 to 56 mm, f/3.62 to 5.85

- lens: US5644434A/embodiment-2
- source: US5644434A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.7 to 56
- f_number: 3.62 to 5.85
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolata Co. Ltd. from the patent "Zoom lens system". It has 6 elements and 4
aspheric surfaces. The focal length is 28.7 to 56 mm at f/3.62 to 5.85. The table gives 3 positions.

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
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d12 |
|---|---|---|---|---|---|---|
| 1 | 28.7 | 3.62 | not given | 17.5 | 10.481 | 12.650338 |
| 2 | 40 | 4.68 | not given | 10.526 | 6.382 | 23.87232 |
| 3 | 56 | 5.85 | not given | 1.012 | 4.5 | 34.780763 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -618.001 | 1 | 1.6935 / 50.29 | element 1 |
| 2 | 17.058 | 1.131 | air |  |
| 3 | 17.99 | 4.8 | 1.807 / 39.79 | element 2 |
| 4 | 43.453 | d4 | air | asphere |
| 5 | 37.22 | 2.819 | 1.80518 / 25.43 | element 3, asphere |
| 6 | 20.296 | 0.627 | air | asphere |
| 7 | 29.694 | 4.375 | 1.48749 / 70.44 | element 4 |
| 8 | -10.29 | d8 | air |  |
| 9 | -95.67 | 3.35 | 1.5251 / 56.38 | element 5, asphere |
| 10 | -24.843 | 4.576 | air |  |
| 11 | -9.611 | 1 | 1.48749 / 70.44 | element 6 |
| 12 | 1784.089 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 4 | 0 | 0 | -2.191E-06 | 0 | 8.1146E-09 | 0 | -2.1505E-10 | 0 |
| 5 | 0 | 0 | -4.1693E-04 | 0 | -2.2617E-06 | 0 | -1.8938E-08 | 0 |
| 6 | 0 | 0 | -3.1075E-04 | 0 | -5.1679E-07 | 0 | 1.9094E-08 | 0 |
| 9 | 0 | 5.5964E-05 | 3.9386E-05 | -2.021E-07 | -4.2301E-08 | -3.0934E-08 | 2.1613E-08 | -2.7773E-09 |

| surface | A10 | A11 | A12 |
|---|---|---|---|
| 4 | 7.6748E-13 | 0 | 0 |
| 5 | -1.0685E-10 | 0 | 0 |
| 6 | 1.279E-10 | 0 | 0 |
| 9 | 7.2601E-11 | 1.1466E-13 | 1.0923E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.7 | mm | 0.115 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 40 | mm | 0.16 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 56 | mm | 0.224 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
