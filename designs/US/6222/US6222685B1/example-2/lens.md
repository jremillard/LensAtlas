# Camera lens, 5 elements, 6.19 mm

- lens: US6222685B1/example-2
- source: US6222685B1
- example: Example 2, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.19
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Imaging lens". It has 5 elements and
one aspheric surface. The focal length is 6.19 mm.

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
| 1 | 15.9048 | 2.04477 | 1.72 / 50.3 | element 1, asphere |
| 2 | 4.3923 | 5 | air |  |
| 3 | 11.5649 | 1.75069 | 1.84666 / 23.8 | element 2 |
| 4 | 78.3111 | 5.93685 | air |  |
| 5 | -38.0331 | 0.91204 | 1.84666 / 23.8 | element 3 |
| 6 | 6.5164 | 2.79182 | 1.713 / 53.9 | element 4 |
| 7 | -10.0014 | 0.20012 | air |  |
| 8 | 14.1156 | 1.98059 | 1.835 / 43 | element 5 |
| 9 | -74.8459 | 3 | air |  |
| 10 | infinity | 4.328 | 1.51633 / 64.1 |  |
| 11 | infinity | 4.025674 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 2.874452E-04 | 3.831024E-07 | 3.341652E-08 | 1.626714E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.19 | mm | 0.0248 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
