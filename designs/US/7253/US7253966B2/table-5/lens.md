# Zoom lens, 9 elements, 18.5 mm, f/3.4

- lens: US7253966B2/table-5
- source: US7253966B2
- example: Table 5, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.5
- f_number: 3.4
- half_field_deg: 38.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 9 elements and one
aspheric surface. The focal length is 18.5 mm at f/3.4, with a half field of 38.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 40.91 behind surface 10, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 312.109 | 3.01 | 1.69895 / 30.1 | element 1 |
| 2 | -312.109 | 0.1 | air |  |
| 3 | 64.488 | 1.2 | 1.8061 / 40.9 | element 2 |
| 4 | 18.496 | 5.94 | air |  |
| 5 | 62.964 | 1 | 1.6968 / 55.5 | element 3 |
| 6 | 19.094 | 4.46 | air |  |
| 7 | 31.531 | 4.47 | 1.69895 / 30.1 | element 4 |
| 8 | 944.83 | 0.2 | air |  |
| 9 | 94.199 | 1.8 | 1.52538 / 56.3 | element 5 |
| 10 | 53.793 | 41.51 | air | asphere |
| 11 | 42.43 | 2.06 | 1.58913 / 61.2 | element 6 |
| 12 | -128.075 | 0.54 | air |  |
| 13 | 21.28 | 6.75 | 1.51633 / 64.1 | element 7 |
| 14 | -190.813 | 1.63 | air |  |
| 15 | -41.497 | 6 | 1.6727 / 32.1 | element 8 |
| 16 | 18.552 | 0.83 | air |  |
| 17 | 42.12 | 4.37 | 1.51742 / 52.4 | element 9 |
| 18 | -23.252 | 37.381754 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 10 | 0 | -1.6052E-05 | -2.7457E-08 | 2.0213E-11 | -3.4272E-13 | 2.1019E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.5 | mm | 0.074 | printed | lens table of Table 5 in text.md |
| bf | paraxial focus from the last surface of the table |  | 37.4 | mm | 0.15 | printed | lens table of Table 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
