# Zoom lens, 17 elements, 12.3 to 34.5 mm

- lens: US7508594B2/table-3
- source: US7508594B2
- example: Table 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.3 to 34.5
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "Wide-angle zoom lens system". It has 17 elements
and 3 aspheric surfaces. The focal length is 12.3 to 34.5 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d15 | d21 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 12.3 | not given | not given | 29.61 | 2.96 | 9.36 | 37.874524 |
| 2 | 20 | not given | not given | 13.12 | 6.27 | 6.88 | 46.945124 |
| 3 | 34.5 | not given | not given | 3.94 | 11.77 | 2.2 | 61.828311 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 83.806 | 2.2 | 1.7725 / 49.6 | element 1, asphere |
| 2 | 23.704 | 4.8 | air |  |
| 3 | 42.658 | 1.7 | 1.772 / 49.6 | element 2 |
| 4 | 21.41 | 4.2 | air |  |
| 5 | 55.556 | 1.5 | 1.804 / 41.1 | element 3 |
| 6 | 60.074 | 7.7 | air | asphere |
| 7 | -78.903 | 1.6 | 1.804 / 46.6 | element 4 |
| 8 | 29.209 | 1.61 | air |  |
| 9 | 32.968 | 3.55 | 1.74935 / 27.6 | element 5 |
| 10 | -536.613 | d10 | air |  |
| 11 | 36.07 | 1 | 1.80518 / 25.4 | element 6 |
| 12 | 17.456 | 4.51 | 1.55202 / 51.1 | element 7 |
| 13 | -51.973 | 0.1 | air |  |
| 14 | 23.284 | 3.5 | 1.497 / 81.6 | element 8 |
| 15 | -100.265 | d15 | air |  |
| 16 | -67.918 | 2.23 | 1.84699 / 23.8 | element 9 |
| 17 | -15.648 | 1.2 | 1.8061 / 40.9 | element 10 |
| 18 | 70.896 | 1.09 | air |  |
| 19 | -38.916 | 1 | 1.804 / 46.6 | element 11 |
| 20 | 16.575 | 2.86 | 1.68419 / 30.8 | element 12 |
| 21 | -136.202 | d21 | air |  |
| 22 | 47.505 | 4.49 | 1.497 / 81.6 | element 13 |
| 23 | -18.378 | 0.1 | air |  |
| 24 | -80.669 | 5.03 | 1.49788 / 68.9 | element 14 |
| 25 | -13.545 | 1 | 1.79973 / 28.9 | element 15 |
| 26 | -63.739 | 0.1 | air |  |
| 27 | -523.909 | 0.1 | 1.52972 / 42.7 | element 16, asphere |
| 28 | -523.909 | 2.34 | 1.48749 / 70.2 | element 17 |
| 29 | -41.321 | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.6843E-05 | -2.0067E-08 | 1.4141E-11 | 7.546E-15 |
| 6 | 0 | 9.7713E-06 | 6.716E-09 | -2.5828E-10 | 8.5535E-13 |
| 27 | 0 | -1.3257E-05 | 1.6564E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.3 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.88 | mm | 0.152 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 20 | mm | 0.08 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 46.97 | mm | 0.188 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 34.5 | mm | 0.138 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 61.92 | mm | 0.248 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
