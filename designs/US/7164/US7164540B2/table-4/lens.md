# Zoom lens, 9 elements, 28.5 mm, f/4.8

- lens: US7164540B2/table-4
- source: US7164540B2
- example: Table 4, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.5
- f_number: 4.8
- half_field_deg: 37.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 9 elements and 4
aspheric surfaces. The focal length is 28.5 mm at f/4.8, with a half field of 37.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.7 behind surface 12, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -28.382 | 1 | 1.84666 / 23.8 | element 1 |
| 2 | -51.19 | 0.1 | air |  |
| 3 | 34 | 3 | 1.60311 / 60.7 | element 2 |
| 4 | -50.661 | 1.8 | air |  |
| 5 | -16.815 | 1 | 1.7725 / 49.6 | element 3, asphere |
| 6 | 10.426 | 2.86 | 1.80518 / 25.4 | element 4 |
| 7 | 28.589 | 3.1 | air |  |
| 8 | 10.888 | 1 | 1.80518 / 25.4 | element 5 |
| 9 | 7.502 | 3.7 | 1.58913 / 61.2 | element 6 |
| 10 | -108.815 | 0.2 | air | asphere |
| 11 | 43.46 | 2.4 | 1.51633 / 64.1 | element 7 |
| 12 | -21.272 | 11.63 | air |  |
| 13 | -113.135 | 2.8 | 1.58547 / 29.9 | element 8, asphere |
| 14 | -23.031 | 3.16 | air | asphere |
| 15 | -9.678 | 1.3 | 1.72916 / 54.7 | element 9 |
| 16 | 768.406 | 8.00428 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | 3.322E-05 | 3.9879E-07 | -3.5918E-09 |
| 10 | 0 | 1.6388E-04 | 1.0725E-06 | -1.0973E-08 |
| 13 | 0 | 5.742E-05 | 6.1735E-07 | 1.0702E-08 |
| 14 | 0 | -4.6592E-05 | 1.0334E-06 | 6.0275E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.5 | mm | 0.114 | printed | lens table of Table 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 8 | mm | 0.051 | printed | lens table of Table 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
