# Miniature camera lens, 6 elements, 1.2 mm, f/2

- lens: US8953254B2/example-13
- source: US8953254B2
- example: Example 13, TABLE-US-00025 in text.md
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
| 1 | 0.499 | 0.218 | 1.535 / 56.3 | element 1, asphere |
| 2 | 33.487 | 0.027 | air | asphere |
| 3 | 51.940 | 0.079 | 1.636 / 23.8 | element 2, asphere |
| 4 | 1.036 | 0.099 | air | asphere |
| 5 | 1.238 | 0.106 | 1.535 / 56.3 | element 3, asphere |
| 6 | 1.727 | 0.083 | air | asphere |
| 7 | -1.909 | 0.099 | 1.636 / 23.8 | element 4, asphere |
| 8 | -1.607 | 0.086 | air | asphere |
| 9 | -1.309 | 0.153 | 1.535 / 56.3 | element 5, asphere |
| 10 | -0.755 | 0.031 | air | asphere |
| 11 | 0.477 | 0.19 | 1.535 / 56.3 | element 6, asphere |
| 12 | 0.270 | 0.15 | air | asphere |
| 13 | infinity | 0.027 | 1.518 / 64.1 | filter or cover glass |
| 14 | infinity | 0.151 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.43669 | 0 | -8.7039E-01 | 0 | 4.639E+00 | 0 | -1.1237E+02 | 0 | -5.6977E+02 | 0 | 1.0871E+03 | 1.3455E+05 | -1.4233E+06 |
| 2 | 10 | 0 | -2.4049E+00 | 0 | 6.7181E+01 | 0 | -1.1088E+03 | 0 | 2.871E+03 | 0 | 4.7107E+04 | -4.3894E+05 | 1.0969E+06 |
| 3 | 10 | -1.0325E-01 | -5.0143E-01 | -3.1878E+01 | 4.5689E+02 | -2.0614E+03 | 4.8765E+03 | -9.5449E+03 | 1.1959E+04 | 0 | 0 | 0 | 0 |
| 4 | -2.1351 | 1.07E-01 | -4.325E+00 | 2.525E+01 | 2.109E+01 | -8.9438E+01 | -1.604E+02 | -1.3472E+03 | 5.6023E+03 | 0 | 0 | 0 | 0 |
| 5 | 0 | -1.626E-01 | -3.0048E+00 | -6.5493E+00 | 2.3052E+01 | 3.444E+01 | -1.0997E+02 | -2.3423E+02 | 1.6839E+02 | 0 | 0 | 0 | 0 |
| 6 | -12.973 | -2.3462E-01 | -2.2218E+00 | 2.8069E+00 | -5.4398E+00 | -5.1564E+01 | 1.741E+02 | 5.1303E+02 | -1.8428E+03 | 0 | 0 | 0 | 0 |
| 7 | 0 | -2.2733E-01 | -3.924E+00 | -1.2962E+01 | 1.2828E+02 | 7.0305E+01 | -2.5147E+03 | 7.816E+03 | -8.0932E+03 | 0 | 0 | 0 | 0 |
| 8 | 10 | 1.6881E+00 | -1.4925E+01 | 3.355E+01 | -2.2143E+01 | -6.5509E+00 | 4.7221E+01 | -4.1456E+01 | 3.0981E+01 | 0 | 0 | 0 | 0 |
| 9 | 0.24606 | 3.0559E+00 | 1.6847E+00 | -2.4831E+01 | 6.8605E+00 | 1.343E+02 | -1.9385E+02 | -2.1709E+02 | 7.3053E+01 | 1.3646E+03 | -1.3238E+03 | 0 | 0 |
| 10 | 0 | 7.9859E-01 | 1.0054E+01 | -1.0143E+01 | -3.4201E+01 | 1.966E+01 | 5.122E+01 | 4.3582E+01 | -3.451E+01 | -2.3331E+02 | 1.9623E+02 | 0 | 0 |
| 11 | -12 | 0 | -2.8984E+00 | 0 | 7.3675E+00 | 0 | -3.0261E+00 | 0 | -8.3237E+00 | 0 | 9.7743E-01 | 7.5111E+00 | 0 |
| 12 | -3.5343 | -1.5655E+00 | 1.4746E+00 | 1.2127E+00 | -4.8035E+00 | 5.0169E+00 | -9.4686E+00 | 1.1259E+01 | 4.1156E-01 | -5.7748E+00 | 1.2174E+00 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.2 | mm | 0.0996 | printed | TABLE-US-00025 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- In the last row of the aspheric table the minus sign of A8 of surface 12 is torn off in the text
  ("-- 9.4686E+00"), so A8 was missing here and A9 had its value. With both terms the rays at 30
  degrees meet within 1 micrometer.
