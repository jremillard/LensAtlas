# Zoom lens, 9 elements, 28.5 mm, f/5.3

- lens: US7164540B2/table-6
- source: US7164540B2
- example: Table 6, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.5
- f_number: 5.3
- half_field_deg: 36.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 9 elements and 4
aspheric surfaces. The focal length is 28.5 mm at f/5.3, with a half field of 36.5 degrees.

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
- Half field: 36.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -32.378 | 1.2 | 1.84666 / 23.8 | element 1 |
| 2 | -58.898 | 0.1 | air |  |
| 3 | 40.369 | 2.8 | 1.618 / 63.4 | element 2 |
| 4 | -53.821 | 1.88 | air |  |
| 5 | -17.75 | 1.2 | 1.804 / 46.6 | element 3, asphere |
| 6 | 10.593 | 2.99 | 1.78472 / 25.7 | element 4 |
| 7 | 42.692 | 3.6 | air |  |
| 8 | 10.938 | 1.2 | 1.84666 / 23.8 | element 5 |
| 9 | 7.588 | 3.8 | 1.6097 / 57.8 | element 6 |
| 10 | -246.158 | 0.2 | air | asphere |
| 11 | 55.976 | 2.27 | 1.51633 / 64.1 | element 7 |
| 12 | -22.315 | 12.06 | air |  |
| 13 | -72.551 | 2.6 | 1.68893 / 31.1 | element 8, asphere |
| 14 | -21.066 | 3.05 | air | asphere |
| 15 | -9.828 | 1.4 | 1.72916 / 54.7 | element 9 |
| 16 | 477.075 | 8.311145 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | 3.0189E-05 | 3.6711E-07 | -4.2456E-09 |
| 10 | 0 | 1.5502E-04 | 1.0025E-06 | -1.0973E-08 |
| 13 | 0 | 5.1569E-05 | 9.4227E-07 | 7.6974E-09 |
| 14 | 0 | -1.9688E-05 | 1.1413E-06 | 6.0275E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.5 | mm | 0.114 | printed | lens table of Table 6 in text.md |
| bf | paraxial focus from the last surface of the table |  | 8.3 | mm | 0.051 | printed | lens table of Table 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
