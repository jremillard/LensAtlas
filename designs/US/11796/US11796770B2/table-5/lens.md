# Miniature camera lens, 6 elements, 9 mm, f/2.25

- lens: US11796770B2/table-5
- source: US11796770B2
- example: Table 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9
- f_number: 2.25
- half_field_deg: 22.33
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Raytech Optical (Changzhou) Co., Ltd. from the patent "Camera optical
lens". It has 6 elements and 12 aspheric surfaces. The focal length is 9 mm at f/2.25, with a half
field of 22.33 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.788 behind surface 1, as printed in the patent.
- F-number 2.25 (focal length divided by entrance pupil diameter).
- Half field: 22.33 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.701 | 1.396 | 1.5444 / 55.82 | element 1, asphere |
| 2 | -7.754 | 0.211 | air | asphere |
| 3 | 5.184 | 0.451 | 1.6400 / 23.54 | element 2, asphere |
| 4 | 1.732 | 0.335 | air | asphere |
| 5 | 64.033 | 0.532 | 1.5444 / 55.82 | element 3, asphere |
| 6 | -27.831 | 0.374 | air | asphere |
| 7 | 2.222 | 0.249 | 1.5444 / 55.82 | element 4, asphere |
| 8 | 1.944 | 2.409 | air | asphere |
| 9 | -21.369 | 0.866 | 1.6400 / 23.54 | element 5, asphere |
| 10 | -5.674 | 0.617 | air | asphere |
| 11 | -2.227 | 0.981 | 1.5346 / 55.69 | element 6, asphere |
| 12 | -2.773 | 0.086 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 | filter or cover glass |
| 14 | infinity | 0.524 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.26877 | 1.7443E-03 | -1.033E-03 | 3.4578E-04 | 5.3116E-06 | -1.7599E-05 | -1.5436E-06 | 6.5501E-07 | 2.2067E-07 | -5E-08 |
| 2 | -120.23 | 1.0961E-02 | -8.3615E-04 | -2.1321E-04 | 3.8858E-05 | 7.9423E-06 | 8.1454E-07 | -4.8837E-07 | -1.8228E-07 | 2.5557E-08 |
| 3 | -16.358 | 3.2072E-03 | 1.0362E-03 | -2.3071E-04 | -6.9444E-05 | 7.4123E-05 | 1.5197E-05 | -4.0521E-06 | -2.3889E-06 | 4.345E-07 |
| 4 | -4.1521 | 1.9616E-02 | 4.0322E-03 | 1.3946E-03 | 3.23E-04 | 2.1444E-04 | 1.1007E-04 | 1.7212E-05 | -1.7973E-05 | -1.9038E-05 |
| 5 | -1000 | 3.1004E-02 | 1.9084E-02 | 3.4925E-04 | 1.0133E-04 | -4.7232E-04 | -3.6456E-05 | 1.823E-04 | 9.6844E-05 | -7.8701E-05 |
| 6 | 0.0081992 | 4.1738E-02 | -5.016E-03 | -1.526E-03 | -6.8866E-05 | 1.0804E-04 | 3.2786E-04 | 2.2841E-04 | -1.7383E-04 | 0 |
| 7 | -13.32 | -7.1341E-02 | 1.0877E-02 | 4.0283E-03 | -7.1666E-04 | -7.3217E-04 | -4.4195E-05 | 1.1757E-04 | 6.3716E-05 | -2.982E-05 |
| 8 | -9.112 | -5.2356E-02 | 7.978E-03 | 2.118E-03 | -7.045E-04 | -1.5168E-04 | 1.9639E-05 | 1.4921E-05 | 8.1802E-07 | -1.2739E-06 |
| 9 | 29.389 | -5.5752E-03 | 6.3477E-04 | -4.2555E-04 | 6.7588E-05 | -6.3921E-06 | 3.5324E-08 | 4.6402E-08 | 2.017E-10 | -1.545E-10 |
| 10 | 0.64682 | -3.4273E-03 | 4.1625E-04 | -1.2192E-04 | -2.3119E-07 | 2.8454E-06 | -4.9688E-07 | 4.2605E-08 | -2.1707E-09 | 9.4888E-11 |
| 11 | -2.3347 | -2.5719E-03 | -1.6766E-03 | 8.2913E-04 | -1.3277E-04 | 1.1658E-05 | -6.201E-07 | 2.051E-08 | -3.798E-10 | 2.327E-12 |
| 12 | -6.079 | -1.0963E-02 | -7.7933E-04 | 4.8353E-04 | -7.7208E-05 | 6.5129E-06 | -3.3148E-07 | 1.0284E-08 | -1.3999E-10 | 6.374E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9 | mm | 0.036 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Real rays do not meet well with this table: on the axis they miss each other by 20 micrometers at
  a quarter of the aperture and by 300 at 80 percent. The terms are copied right. The patent lists
  one inflection point of surface 6 at 1.375 and no point with zero slope; the printed terms give
  inflection points at 0.27 and 1.31, so probably several terms of surface 6 are misprinted. They
  could not be restored.
- Field: the patent also prints the image height 4 mm.
