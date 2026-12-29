# Camera lens, 5 elements, 6.19 mm

- lens: US6222685B1/example-4
- source: US6222685B1
- example: Example 4, in text.md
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
| 1 | 15.0393 | 2.25 | 1.835 / 43 | element 1, asphere |
| 2 | 5.0265 | 8 | air |  |
| 3 | 13.0974 | 1.78234 | 1.84666 / 23.8 | element 2 |
| 4 | -1141.4483 | 5.83976 | air |  |
| 5 | -21.5516 | 1.17816 | 1.84666 / 23.8 | element 3 |
| 6 | 6.0387 | 2.83105 | 1.72 / 50.3 | element 4 |
| 7 | -10.5416 | 0.2 | air |  |
| 8 | 12.1764 | 1.98064 | 1.835 / 43 | element 5 |
| 9 | -12315.2709 | 3 | air |  |
| 10 | infinity | 4.328 | 1.51633 / 64.1 |  |
| 11 | infinity | 4.219144 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.592999E-04 | 6.717857E-07 | 6.87177E-09 | 1.673892E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.19 | mm | 0.0248 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
