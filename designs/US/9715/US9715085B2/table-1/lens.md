# Eyepiece, 4 elements, 16.01 mm

- lens: US9715085B2/table-1
- source: US9715085B2
- example: Table 1, in text.md
- type: eyepiece
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.01
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by RICOH IMAGING COMPANY, LTD. from the patent "Eyepiece optical system". It has 4
elements and 5 aspheric surfaces. The focal length is 16.01 mm.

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
| 1 | -5.936 | 3.736 | 1.62133 / 24.9 | element 1, asphere |
| 2 | -15.838 | 0.1 | air |  |
| 3 | 8.966 | 6.342 | 1.52538 / 56.3 | element 2, asphere |
| 4 | -9.409 | 2.26 | air | asphere |
| 5 | -8.408 | 1.7 | 1.62133 / 24.9 | element 3, asphere |
| 6 | -42.864 | 0.5 | air |  |
| 7 | -41.54 | 4.425 | 1.52538 / 56.3 | element 4 |
| 8 | -9.64 | 14.935356 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 5.818E-04 | 2.065E-05 | -5.04E-07 | 1.996E-08 |
| 3 | 0 | -4.635E-04 | 2.405E-06 | -1.404E-08 | -4.128E-10 |
| 4 | 0 | 6.187E-04 | -2.784E-06 | 4.633E-08 | -1.025E-10 |
| 5 | 0 | 3.351E-04 | 1.164E-06 | 6.606E-09 | 5.481E-10 |
| 8 | 0 | 7.655E-05 | 2.2E-06 | -1.626E-08 | 2.334E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.01 | mm | 0.064 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
