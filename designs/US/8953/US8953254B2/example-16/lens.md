# Miniature camera lens, 6 elements, 1.2 mm, f/2

- lens: US8953254B2/example-16
- source: US8953254B2
- example: Example 16, TABLE-US-00031 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.2
- f_number: 2
- half_field_deg: 37.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Sony Corporation from the patent "Image pickup lens and image pickup
unit". It has 6 elements and 12 aspheric surfaces. The focal length is 1.2 mm at f/2, with a half
field of 37.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.082 behind surface 1, as printed in the patent.
- F-number 2 (focal length divided by entrance pupil diameter).
- Half field: 37.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.478 | 0.223 | 1.535 / 56.3 | element 1, asphere |
| 2 | 33.487 | 0.02 | air | asphere |
| 3 | -8.262 | 0.079 | 1.636 / 23.8 | element 2, asphere |
| 4 | 1.255 | 0.106 | air | asphere |
| 5 | 1.329 | 0.121 | 1.535 / 56.3 | element 3, asphere |
| 6 | 2.063 | 0.077 | air | asphere |
| 7 | -1.207 | 0.099 | 1.636 / 23.8 | element 4, asphere |
| 8 | -1.641 | 0.074 | air | asphere |
| 9 | 2.719 | 0.131 | 1.535 / 56.3 | element 5, asphere |
| 10 | 5.459 | 0.045 | air | asphere |
| 11 | 0.415 | 0.186 | 1.535 / 56.3 | element 6, asphere |
| 12 | 0.307 | 0.124 | air | asphere |
| 13 | infinity | 0.027 | 1.518 / 64.1 | filter or cover glass |
| 14 | infinity | 0.151 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.1989 | 0 | -4.8891E-01 | 0 | -8.9354E-01 | 0 | -2.3704E+00 | 0 | -1.3571E+03 | 0 | -2.6739E+03 | 0 | 2.368E+05 | 0 | -2.1554E+06 |
| 2 | 10 | 0 | -3.0443E+00 | 0 | 7.7679E+01 | 0 | -1.2643E+03 | 0 | 2.5312E+03 | 0 | 5.304E+04 | 0 | -3.7442E+05 | 0 | 6.1818E+05 |
| 3 | 10 | 1.7845E-03 | -1.2083E+00 | -3.0281E+01 | 4.7386E+02 | -2.0733E+03 | 4.6584E+03 | -9.9692E+03 | 1.443E+04 | 0 | 0 | 0 | 0 | 0 | 0 |
| 4 | 0.78272 | 2.881E-01 | -5.1726E+00 | 3.3554E+01 | 1.1631E+00 | -1.1025E+02 | -1.1059E+02 | -1.0649E+03 | 5.8842E+03 | 0 | 0 | 0 | 0 | 0 | 0 |
| 5 | 0 | -5.8626E-01 | 2.33E+00 | -3.3559E+01 | 8.2954E+01 | 1.523E+01 | -2.6097E+02 | -4.963E+02 | 1.2407E+03 | 0 | 0 | 0 | 0 | 0 | 0 |
| 6 | 10.558 | -1.374E-01 | -5.189E+00 | 1.9447E+01 | -2.784E+01 | -1.2223E+02 | 2.1758E+02 | 1.1242E+03 | -2.6646E+03 | 0 | 0 | 0 | 0 | 0 | 0 |
| 7 | 0 | -1.4187E+00 | 6.2694E-01 | -1.5822E+01 | 1.3335E+02 | 7.6866E+01 | -2.5393E+03 | 7.6796E+03 | -7.8791E+03 | 0 | 0 | 0 | 0 | 0 | 0 |
| 8 | 10 | -5.5657E-01 | -9.5293E+00 | 3.6562E+01 | -3.0536E+01 | -1.5448E+01 | 5.5728E+01 | -1.756E+01 | -3.5319E+01 | 0 | 0 | 0 | 0 | 0 | 0 |
| 9 | 11.792 | 7.1255E-01 | 3.8597E+00 | -1.9766E+01 | -2.4214E+00 | 1.2126E+02 | -1.9093E+02 | -1.879E+02 | 1.1328E+02 | 1.3734E+03 | -1.4327E+03 | 0 | 0 | 0 | 0 |
| 10 | 0 | -9.264E-01 | 1.1039E+01 | -1.3808E+01 | -2.9845E+01 | 2.9167E+01 | 4.6853E+01 | 2.0347E+01 | -3.641E+01 | -1.913E+02 | 1.6759E+02 | 0 | 0 | 0 | 0 |
| 11 | -12 | 0 | -4.0918E+00 | 0 | 1.4984E+01 | 0 | -1.6548E+01 | 0 | -8.2909E+00 | 0 | 1.5864E+01 | 0 | 9.4964E-01 | 0 | 0 |
| 12 | -4.4255 | -6.0602E-01 | -3.0148E+00 | 9.1746E+00 | -9.5584E+00 | 9.514E-01 | -4.7642E+00 | 1.6305E+01 | -2.9103E+00 | -1.2168E+01 | 5.3354E+00 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.2 | mm | 0.062 | printed | TABLE-US-00031 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
