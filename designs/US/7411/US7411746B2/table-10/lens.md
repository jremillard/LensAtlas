# Camera lens, 9 elements, 21.6 mm

- lens: US7411746B2/table-10
- source: US7411746B2
- example: Table 10, TABLE-US-00010 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 21.6
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Hoya Corporation from the patent "Wide-angle lens system". It has 9 elements and
one aspheric surface. The focal length is 21.6 mm.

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
| 1 | 34.013 | 3 | 1.65123 / 50.7 | element 1 |
| 2 | 140.405 | 0.1 | air |  |
| 3 | 19.461 | 1.1 | 1.883 / 40.8 | element 2 |
| 4 | 8.178 | 6.91 | air |  |
| 5 | 61.28 | 1.12 | 1.62216 / 57.4 | element 3 |
| 6 | 8.991 | 3.81 | 1.68167 / 29.9 | element 4 |
| 7 | -70.997 | 3.5 | air |  |
| 8 | -17.683 | 4.64 | 1.71853 / 37.9 | element 5 |
| 9 | -8.6 | 1 | 1.80474 / 25.3 | element 6 |
| 10 | infinity | 2.71 | 1.60388 / 60.6 | element 7 |
| 11 | -14.186 | 0.1 | air |  |
| 12 | -72.209 | 0.1 | 1.52972 / 42.7 | element 8, asphere |
| 13 | -63.226 | 2.37 | 1.7725 / 49.7 | element 9 |
| 14 | -18.311 | 36.694355 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 12 | 0 | -2.918E-05 | -7.9849E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 21.6 | mm | 0.0864 | printed | TABLE-US-00010 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 36.7 | mm | 0.147 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
