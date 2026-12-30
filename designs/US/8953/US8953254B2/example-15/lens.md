# Miniature camera lens, 6 elements, 1.2 mm, f/2

- lens: US8953254B2/example-15
- source: US8953254B2
- example: Example 15, TABLE-US-00029 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.2
- f_number: 2
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Sony Corporation from the patent "Image pickup lens and image pickup
unit". It has 6 elements and 12 aspheric surfaces. The focal length is 1.2 mm at f/2, with a half
field of 38 degrees.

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
- Half field: 38 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.499 | 0.222 | 1.535 / 56.3 | element 1, asphere |
| 2 | 33.487 | 0.02 | air | asphere |
| 3 | 20.750 | 0.079 | 1.636 / 23.8 | element 2, asphere |
| 4 | 1.039 | 0.108 | air | asphere |
| 5 | 1.869 | 0.121 | 1.535 / 56.3 | element 3, asphere |
| 6 | 5.088 | 0.078 | air | asphere |
| 7 | -1.449 | 0.099 | 1.636 / 23.8 | element 4, asphere |
| 8 | -1.662 | 0.101 | air | asphere |
| 9 | -25.886 | 0.132 | 1.535 / 56.3 | element 5, asphere |
| 10 | -1.964 | 0.045 | air | asphere |
| 11 | 0.480 | 0.186 | 1.535 / 56.3 | element 6, asphere |
| 12 | 0.295 | 0.136 | air | asphere |
| 13 | infinity | 0.027 | 1.518 / 64.1 | filter or cover glass |
| 14 | infinity | 0.151 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.4093 | 0 | -6.3562E-01 | 0 | -8.351E-01 | 0 | -3.1726E+01 | 0 | -6.5742E+02 | 0 | -2.9829E+03 | 1.2904E+05 | -1.1374E+06 |
| 2 | 10 | 0 | -2.6923E+00 | 0 | 7.321E+01 | 0 | -1.1308E+03 | 0 | 2.6551E+03 | 0 | 4.7501E+04 | -4.2191E+05 | 1.0798E+06 |
| 3 | 10 | -5.0766E-02 | -1.2371E+00 | -3.2151E+01 | 4.6452E+02 | -2.0513E+03 | 4.849E+03 | -9.6412E+03 | 1.2092E+04 | 0 | 0 | 0 | 0 |
| 4 | -3.4503 | 2.6283E-01 | -4.765E+00 | 2.6103E+01 | 1.3957E+01 | -9.187E+01 | -7.7447E+01 | -1.1378E+03 | 4.909E+03 | 0 | 0 | 0 | 0 |
| 5 | 0 | -4.1674E-01 | 1.3935E+00 | -2.8266E+01 | 6.4828E+01 | 1.7115E+01 | -1.733E+02 | -6.1065E+02 | 1.3717E+03 | 0 | 0 | 0 | 0 |
| 6 | -10.485 | -1.3257E-01 | -4.0047E+00 | 1.2441E+01 | -1.5574E+01 | -1.1961E+02 | 1.7699E+02 | 9.3493E+02 | -2.025E+03 | 0 | 0 | 0 | 0 |
| 7 | 0 | -3.8158E-01 | -4.163E+00 | -1.1869E+01 | 1.3991E+02 | 7.2511E+01 | -2.5976E+03 | 7.6055E+03 | -7.3033E+03 | 0 | 0 | 0 | 0 |
| 8 | 10 | 8.4122E-01 | -1.3566E+01 | 3.5144E+01 | -2.2191E+01 | -7.4424E+00 | 5.3986E+01 | -4.0183E+01 | -5.0804E+01 | 0 | 0 | 0 | 0 |
| 9 | -10.115 | 1.7408E+00 | 3.3012E+00 | -2.4096E+01 | 3.881E+00 | 1.3084E+02 | -1.9284E+02 | -2.0971E+02 | 8.3128E+01 | 1.3681E+03 | -1.3499E+03 | 0 | 0 |
| 10 | 0 | 2.0828E-01 | 9.8299E+00 | -1.1472E+01 | -3.3133E+01 | 2.3386E+01 | 5.303E+01 | 3.7832E+01 | -3.9692E+01 | -2.3137E+02 | 1.9522E+02 | 0 | 0 |
| 11 | -12 | 0 | -3.6124E+00 | 0 | 1.1744E+01 | 0 | -8.5685E+00 | 0 | -1.161E+01 | 0 | 4.2966E+00 | 1.1766E+01 | 0 |
| 12 | -4.0769 | -7.7845E-01 | -1.6106E+00 | 5.4831E+00 | -5.8845E+00 | 2.9247E+00 | -9.2176E+00 | 1.3342E+01 | 4.2428E-01 | -6.7634E+00 | 9.1826E-01 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.2 | mm | 0.0877 | printed | TABLE-US-00029 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- In the last row of the aspheric table A8 of surface 12 was missing here and A9 had its value. With
  both terms the rays at 30 degrees meet within 1 micrometer instead of about 60.
