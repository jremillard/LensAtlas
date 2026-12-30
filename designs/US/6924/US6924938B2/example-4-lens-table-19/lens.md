# Zoom lens, 12 elements, 7.699 to 33.105 mm

- lens: US6924938B2/example-4-lens-table-19
- source: US6924938B2
- example: Example 4 lens table 19, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.699 to 33.105
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens, camera, and mobile information
terminal". It has 12 elements and 5 aspheric surfaces. The focal length is 7.699 to 33.105 mm. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d19 | d21 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 7.699 | not given | not given | 1 | 14.123 | 6.74 | 3.783 | 2.22 | 1.95434 |
| 2 | 15.247 | not given | not given | 7.828 | 7.295 | 3.383 | 4.658 | 5.874 | 0.773177 |
| 3 | 33.105 | not given | not given | 14.072 | 1.05 | 1 | 3.582 | 9.089 | 0.986523 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.559 | 1.2 | 1.84666 / 23.78 | element 1 |
| 2 | 23.072 | 1.758 | 1.62041 / 60.34 | element 2 |
| 3 | 34.177 | 0.1 | air |  |
| 4 | 17.934 | 2.983 | 1.72916 / 54.67 | element 3, asphere |
| 5 | 197.504 | d5 | air |  |
| 6 | 144.256 | 0.8 | 1.834 / 37.34 | element 4, asphere |
| 7 | 6.811 | 2.436 | air |  |
| 8 | -16.739 | 0.8 | 1.48749 / 70.44 | element 5 |
| 9 | 9.138 | 2.027 | 1.80518 / 25.46 | element 6 |
| 10 | 89.18 | d10 | air |  |
| 11 | infinity | 1.223 | air | stop |
| 12 | 11.254 | 1.368 | 1.48749 / 70.44 | element 7, asphere |
| 13 | 32.211 | d13 | air |  |
| 14 | 10.567 | 2.831 | 1.48749 / 70.44 | element 8, asphere |
| 15 | -17.288 | 0.1 | air |  |
| 16 | 21.737 | 0.8 | 1.603 / 38 | element 9 |
| 17 | 11.694 | 1.652 | 1.487 / 70.4 | element 10 |
| 18 | 20 | 0.978 | 1.923 / 20.9 | element 11 |
| 19 | 9.504 | d19 | air |  |
| 20 | 11.96 | 7.034 | 1.48749 / 70.44 | element 12, asphere |
| 21 | 72.212 | d21 | air |  |
| 22 | infinity | 0.927 | air |  |
| 23 | infinity | 0.8 | air |  |
| 24 | infinity | 0.5 | 1.5 / 64 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.273 | -3.577E-06 | 1.296E-09 | -2.017E-10 | 8.571E-13 |
| 6 | 378.65 | 6.767E-05 | -9.957E-07 | 1.095E-08 | -2.145E-10 |
| 12 | -2.23 | 1.111E-04 | -3.23E-06 | 1.823E-07 | -6.12E-09 |
| 14 | -1.59 | -8.528E-05 | 6.634E-07 | -4.513E-08 | 7.328E-10 |
| 20 | -1.305 | -4.698E-05 | -2.384E-06 | 9.838E-08 | -1.359E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.699 | mm | 0.0308 | printed | lens table of Example 4 lens table 19 in text.md |
| f_2 | focal length | position 2 | 15.247 | mm | 0.061 | printed | lens table of Example 4 lens table 19 in text.md |
| f_3 | focal length | position 3 | 33.105 | mm | 0.132 | printed | lens table of Example 4 lens table 19 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The text gives the ranges of example 3 for the focal length, F-number and field of this lens. They
  do not belong to it, so they are left out.
- The last air space d21 cannot be right as printed at the wide end: with it the image moves by some
  millimetres against the filter while zooming. The sum of d14 or d13, d19, d21 and the distance to
  the image is the same at all positions, so only the split between d21 and the last distance is
  wrong. The focal lengths do not depend on it.
