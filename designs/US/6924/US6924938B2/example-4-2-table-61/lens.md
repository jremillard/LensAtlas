# Zoom lens of a digital camera, 12 elements, 7.697 to 33.102 mm

- lens: US6924938B2/example-4-2-table-61
- source: US6924938B2
- example: Example 4-2, table 61
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.697 to 33.102
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for a digital camera, by Ricoh, with 5 groups and 5 aspheric surfaces. Three lenses
cemented together in the group behind the stop correct the color errors.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d5 | d10 | d13 | d19 | d21 | bf |
|---|---|---|---|---|---|---|---|
| 1 | 7.697 | 1 | 13.637 | 6.606 | 4.661 | 2.208 | 3.090997 |
| 2 | 15.25 | 7.575 | 7.067 | 3.358 | 5.325 | 5.862 | 2.011314 |
| 3 | 33.102 | 13.616 | 1.02 | 1 | 4.438 | 9.135 | 1.960594 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.161 | 1.2 | 1.84666 / 23.78 | element 1 |
| 2 | 23.691 | 1.839 | 1.62041 / 60.34 | element 2 |
| 3 | 38.33 | 0.1 | air |  |
| 4 | 18.603 | 2.988 | 1.72916 / 54.67 | element 3, asphere |
| 5 | 524.119 | d5 | air |  |
| 6 | 184.692 | 0.8 | 1.834 / 37.34 | element 4, asphere |
| 7 | 6.747 | 2.418 | air |  |
| 8 | -14.187 | 0.804 | 1.48749 / 70.44 | element 5 |
| 9 | 9.514 | 2.187 | 1.80518 / 25.46 | element 6 |
| 10 | 216.27 | d10 | air |  |
| 11 | infinity | 1.033 | air | stop |
| 12 | 11.374 | 1.293 | 1.48749 / 70.44 | element 7, asphere |
| 13 | 27.483 | d13 | air |  |
| 14 | 10.783 | 2.744 | 1.48749 / 70.44 | element 8, asphere |
| 15 | -17.861 | 0.108 | air |  |
| 16 | 16.243 | 1.095 | 1.923 / 20.9 | element 9 |
| 17 | 13.963 | 1.483 | 1.487 / 70.4 | element 10 |
| 18 | 20 | 1.318 | 1.923 / 20.9 | element 11 |
| 19 | 8.652 | d19 | air |  |
| 20 | 12.261 | 5.116 | 1.48749 / 70.44 | element 12, asphere |
| 21 | 442.676 | d21 | air |  |
| 22 | infinity | 0.927 | 1.54892 / 69.31 | filter or cover glass |
| 23 | infinity | 0.8 | air |  |
| 24 | infinity | 0.5 | 1.5 / 64 | filter or cover glass |
| 25 | infinity | bf | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.282 | -3.799E-06 | -2.563E-09 | -1.714E-10 | 7.389E-13 |
| 6 | 541.182 | 6.866E-05 | -7.206E-07 | 2.18E-10 | -2.017E-11 |
| 12 | -2.3 | 1.074E-04 | -2.446E-06 | 1.228E-07 | -4.807E-09 |
| 14 | -1.588 | -8.454E-05 | 8.975E-07 | -4.394E-08 | 6.855E-10 |
| 20 | -1.184 | -3.805E-05 | -2.098E-06 | 8.476E-08 | -1.03E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.697 | mm | 0.030788 | printed | table 63 |
| f_2 | focal length | position 2 | 15.25 | mm | 0.061 | printed | table 63 |
| f_3 | focal length | position 3 | 33.102 | mm | 0.132408 | printed | table 63 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text gives the ranges of example 3-2 for the focal length, F-number and field of this lens.
  They do not belong to it, so they are left out.
- Table 61 prints the space behind surface 10 as "13.637 d2". 13.637 is the wide-angle value of d2,
  the variable space of table 63.
- The last air space d21 cannot be right as printed at the wide end: with it the image moves by
  about a millimetre against the filter while zooming. The sum of d13, d19, d21 and the distance to
  the image is the same at all positions, so only the split between d21 and the last distance is
  wrong. The focal lengths do not depend on it.
- The table was read by an AI from the text of the patent and traced before it was taken.
