# Camera lens, 9 elements, 21.6 mm

- lens: US7411746B2/table-13
- source: US7411746B2
- example: Table 13, TABLE-US-00013 in text.md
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
| 1 | 40.909 | 2.95 | 1.71628 / 53.3 | element 1 |
| 2 | 145.615 | 0.1 | air |  |
| 3 | 17.264 | 1.1 | 1.883 / 40.8 | element 2 |
| 4 | 8.178 | 7.55 | air |  |
| 5 | 72.599 | 1 | 1.69106 / 54.3 | element 3 |
| 6 | 8.991 | 4.97 | 1.7095 / 29.3 | element 4 |
| 7 | -86.925 | 3.65 | air |  |
| 8 | -19.764 | 3.1 | 1.70629 / 40.6 | element 5 |
| 9 | -8.6 | 1.16 | 1.81072 / 25.8 | element 6 |
| 10 | infinity | 2.92 | 1.61693 / 60 | element 7 |
| 11 | -13.576 | 0.1 | air |  |
| 12 | -61.836 | 0.1 | 1.52972 / 42.7 | element 8, asphere |
| 13 | -111.342 | 2.57 | 1.77109 / 49.8 | element 9 |
| 14 | -19.155 | 36.686438 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 12 | 0 | -2.3835E-05 | -8.7028E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 21.6 | mm | 0.0864 | printed | TABLE-US-00013 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 36.7 | mm | 0.147 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
