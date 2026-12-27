# Camera lens, 9 elements, 21.6 mm

- lens: US7411746B2/table-1
- source: US7411746B2
- example: Table 1, TABLE-US-00001 in text.md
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
| 1 | 32.486 | 3.62 | 1.6968 / 55.5 | element 1 |
| 2 | 113.238 | 0.1 | air |  |
| 3 | 20.902 | 1.1 | 1.804 / 46.6 | element 2 |
| 4 | 8.178 | 6.75 | air |  |
| 5 | 36.561 | 1.24 | 1.7725 / 49.6 | element 3 |
| 6 | 8.178 | 5.67 | 1.69895 / 30.1 | element 4 |
| 7 | 6403.341 | 4 | air |  |
| 8 | -20.013 | 2.59 | 1.72916 / 54.7 | element 5 |
| 9 | -8.6 | 1 | 1.74077 / 27.8 | element 6 |
| 10 | infinity | 2.37 | 1.62299 / 58.2 | element 7 |
| 11 | -19.142 | 0.1 | air |  |
| 12 | -65.119 | 0.1 | 1.52972 / 42.7 | element 8, asphere |
| 13 | -69.548 | 2.68 | 1.7725 / 49.6 | element 9 |
| 14 | -14.886 | 36.701028 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 12 | 0 | -4.1055E-05 | -1.2824E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 21.6 | mm | 0.0864 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 36.7 | mm | 0.147 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
