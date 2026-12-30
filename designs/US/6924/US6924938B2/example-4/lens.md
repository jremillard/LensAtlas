# Zoom lens, 12 elements, 7.689 to 33.064 mm

- lens: US6924938B2/example-4
- source: US6924938B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.689 to 33.064
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens, camera, and mobile information
terminal". It has 12 elements and 5 aspheric surfaces. The focal length is 7.689 to 33.064 mm. The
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
| 1 | 7.689 | not given | not given | 1 | 13.998 | 6.67 | 3.688 | 2.209 | 2.314343 |
| 2 | 15.25 | not given | not given | 7.772 | 7.205 | 3.453 | 4.501 | 5.959 | 0.972569 |
| 3 | 33.064 | not given | not given | 13.945 | 1.053 | 1 | 3.66859 | 9.20647 | 0.964446 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.503 | 1.2 | 1.84666 / 23.78 | element 1 |
| 2 | 21.996 | 1.698 | 1.62041 / 60.34 | element 2 |
| 3 | 30.197 | 0.1 | air |  |
| 4 | 17.527 | 3.047 | 1.72916 / 54.67 | element 3, asphere |
| 5 | 200.671 | d5 | air |  |
| 6 | 155.019 | 0.8 | 1.834 / 37.34 | element 4, asphere |
| 7 | 6.861 | 2.456 | air |  |
| 8 | -16.851 | 0.8 | 1.48749 / 70.44 | element 5 |
| 9 | 9.243 | 2 | 1.80518 / 25.46 | element 6 |
| 10 | 83.105 | d10 | air |  |
| 11 | infinity | 1 | air | stop |
| 12 | 11.21 | 1.377 | 1.48749 / 70.44 | element 7, asphere |
| 13 | 37.911 | d13 | air |  |
| 14 | 9.969 | 2.748 | 1.48749 / 70.44 | element 8, asphere |
| 15 | -19.173 | 0.1 | air |  |
| 16 | 13.122 | 0.809 | 1.84666 / 23.78 | element 9 |
| 17 | 8.048 | 1.989 | 1.5168 / 64.2 | element 10 |
| 18 | 17.504 | 1.001 | 1.8061 / 33.27 | element 11 |
| 19 | 7.528 | d19 | air |  |
| 20 | 10.939 | 5.033 | 1.48749 / 70.44 | element 12, asphere |
| 21 | 59.964 | d21 | air |  |
| 22 | infinity | 0.927 | 1.54892 / 69.31 |  |
| 23 | infinity | 0.8 | air |  |
| 24 | infinity | 0.5 | 1.5 / 64 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.269 | -3.464E-06 | -2.33E-09 | -1.572E-10 | 5.415E-13 |
| 6 | 342.566 | 6.456E-05 | -6.388E-07 | 3.854E-09 | -8.387E-11 |
| 12 | -2.213 | 1.125E-04 | -2.702E-06 | 1.473E-07 | -5.625E-09 |
| 14 | -1.535 | -7.893E-05 | 7.904E-07 | -5.165E-08 | 8.763E-10 |
| 20 | -0.886 | -1.084E-05 | -2.426E-06 | 1.491E-07 | -1.923E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.689 | mm | 0.0308 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 15.25 | mm | 0.061 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 33.064 | mm | 0.132 | printed | lens table of Example 4 in text.md |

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
