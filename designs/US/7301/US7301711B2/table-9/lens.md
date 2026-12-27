# Camera lens, 16 elements, 16.48 mm

- lens: US7301711B2/table-9
- source: US7301711B2
- example: Table 9, TABLE-US-00009 in text.md
- type: camera lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.48
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by PENTAX Corporation from the patent "Fast zoom lens system". It has 16 elements and
4 aspheric surfaces. The focal length is 16.48 mm.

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

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 252.376 | 2.4 | 1.84666 / 23.8 | element 1 |
| 2 | 96.113 | 6.24 | 1.713 / 53.9 | element 2 |
| 3 | 1178.869 | 0.2 | air |  |
| 4 | 64.274 | 4.92 | 1.7725 / 49.6 | element 3 |
| 5 | 128.561 | 3.1 | air |  |
| 6 | 57.405 | 0.1 | 1.52972 / 42.7 | element 4, asphere |
| 7 | 44.29 | 1.45 | 1.83481 / 42.7 | element 5 |
| 8 | 13.425 | 6.6 | air |  |
| 9 | -50.307 | 1.2 | 1.83481 / 42.7 | element 6 |
| 10 | 38.535 | 0.4 | air |  |
| 11 | 27.886 | 6.33 | 1.64769 / 33.8 | element 7 |
| 12 | -40.569 | 1.15 | air |  |
| 13 | -22.568 | 1.2 | 1.804 / 46.6 | element 8 |
| 14 | 52.59 | 3.43 | 1.84666 / 23.8 | element 9 |
| 15 | -52.59 | 21.35 | air |  |
| 16 | 53.231 | 3.86 | 1.497 / 81.6 | element 10 |
| 17 | -109.498 | 0.81 | air |  |
| 18 | 33.281 | 6.59 | 1.58636 / 60.9 | element 11 |
| 19 | -70.753 | 4.37 | air | asphere |
| 20 | -22.486 | 1.25 | 1.834 / 37.2 | element 12 |
| 21 | 2576.841 | 5.67 | air |  |
| 22 | 37.054 | 7.71 | 1.497 / 81.6 | element 13 |
| 23 | -37.054 | 0.2 | air |  |
| 24 | 30214.658 | 1.2 | 1.80518 / 25.4 | element 14 |
| 25 | 66.294 | 4.5 | 1.48749 / 70.2 | element 15 |
| 26 | -66.294 | 0.3 | air |  |
| 27 | -500 | 3.73 | 1.58636 / 60.9 | element 16, asphere |
| 28 | -69.895 | 39.005966 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | 0 | 1.7237E-05 | -3.5923E-08 | 8.6357E-11 |
| 19 | 0 | -8.752E-06 | -2.7625E-08 | 0 |
| 27 | 0 | -1.9706E-05 | -1.497E-08 | 9.9911E-11 |
| 28 | 0 | 1.2475E-06 | 8.1231E-09 | 1.3513E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.48 | mm | 0.0659 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 39 | mm | 0.156 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
