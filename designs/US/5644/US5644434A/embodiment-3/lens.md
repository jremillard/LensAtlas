# Zoom lens, 6 elements, 28.7 to 56 mm, f/3.62 to 6.11

- lens: US5644434A/embodiment-3
- source: US5644434A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.7 to 56
- f_number: 3.62 to 6.11
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolata Co. Ltd. from the patent "Zoom lens system". It has 6 elements and 3
aspheric surfaces. The focal length is 28.7 to 56 mm at f/3.62 to 6.11. The table gives 3 positions.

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
| 1 | 28.7 | 3.62 | not given | 18.5 | 12.481 | 10.148002 |
| 2 | 40 | 4.78 | not given | 11.756 | 7.217 | 22.30509 |
| 3 | 56 | 6.11 | not given | 1.314 | 4.2 | 35.273365 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -618.001 | 1 | 1.6968 / 55.43 | element 1 |
| 2 | 19.043 | 1.131 | air |  |
| 3 | 19.247 | 4.8 | 1.807 / 39.79 | element 2 |
| 4 | 51.488 | d4 | air |  |
| 5 | 30.537 | 2.819 | 1.70055 / 30.11 | element 3, asphere |
| 6 | 12.493 | 0.627 | air | asphere |
| 7 | 19.009 | 4.501 | 1.48749 / 70.44 | element 4 |
| 8 | -9.911 | d8 | air |  |
| 9 | -89.543 | 3.35 | 1.5834 / 30.23 | element 5, asphere |
| 10 | -26.69 | 4.576 | air |  |
| 11 | -10.309 | 1 | 1.51823 / 58.96 | element 6 |
| 12 | 1784.089 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 5 | 0 | 0 | -5.2004E-04 | 0 | -1.6282E-06 | 0 | -1.7228E-08 | 0 |
| 6 | 0 | 0 | -4.4161E-04 | 0 | 7.6249E-07 | 0 | 2.2617E-08 | 0 |
| 9 | 0 | 5.5964E-05 | 2.7477E-05 | 2.2326E-06 | -2.6809E-07 | -7.6841E-08 | 2.6384E-08 | -2.2849E-09 |

| surface | A10 | A11 | A12 |
|---|---|---|---|
| 5 | -1.4369E-10 | 0 | 0 |
| 6 | 1.273E-10 | 0 | 0 |
| 9 | 9.2719E-11 | -3.2029E-12 | 3.0877E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.7 | mm | 0.115 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 40 | mm | 0.16 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 56 | mm | 0.224 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
