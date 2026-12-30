# Wide-angle lens, 5 elements, 1.96 mm, f/2.5

- lens: US12399348B2/table-15
- source: US12399348B2
- example: Table 15, TABLE-US-00015 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.96
- f_number: 2.5
- half_field_deg: 55
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Zhejiang Sunny Optics Co., Ltd from the patent "Camera lens group". It has 5
elements and 10 aspheric surfaces. The focal length is 1.96 mm at f/2.5, with a half field of 55
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.0117 behind surface 1, as printed in the patent.
- F-number 2.5 (focal length divided by entrance pupil diameter).
- Half field: 55 degrees.
- Image: surface 13, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.4343 | 0.2809 | 1.55 / 56.1 | element 1, asphere |
| 2 | -1553.3333 | 0.1149 | air | asphere |
| 3 | -2.3967 | 0.2589 | 1.55 / 56.1 | element 2, asphere |
| 4 | -1.5166 | 0.03 | air | asphere |
| 5 | 1.7930 | 0.215 | 1.68 / 19.2 | element 3, asphere |
| 6 | 1.6055 | 0.2728 | air | asphere |
| 7 | -1.2870 | 0.6689 | 1.55 / 56.1 | element 4, asphere |
| 8 | -0.5610 | 0.03 | air | asphere |
| 9 | 1.1733 | 0.328 | 1.62 / 23.5 | element 5, asphere |
| 10 | 0.4913 | 0.4517 | air | asphere |
| 11 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 12 | infinity | 0.348101 | air |  |
| 13 | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -10.8985 | -2.5286E-01 | 3.117E+00 | -1.1051E+02 | 2.0221E+03 | -2.375E+04 | 1.7903E+05 | -8.3729E+05 | 2.2039E+06 | -2.4782E+06 |
| 2 | 90 | -6.1017E-01 | -1.1571E+00 | -8.1833E+00 | 3.7109E+02 | -5.4323E+03 | 4.2784E+04 | -1.8938E+05 | 4.4176E+05 | -4.1722E+05 |
| 3 | -24.4495 | -5.0149E-01 | -5.2419E-01 | 7.1213E+00 | 1.1648E+01 | -6.8504E+02 | 7.2802E+03 | -3.7405E+04 | 9.3082E+04 | -8.8528E+04 |
| 4 | -6.7595 | 2.7536E-01 | -1.1674E+01 | 1.3102E+02 | -8.208E+02 | 3.3741E+03 | -9.0967E+03 | 1.5224E+04 | -1.4395E+04 | 6.0047E+03 |
| 5 | -10.3924 | 3.4014E-01 | -7.8168E+00 | 6.0865E+01 | -3.1076E+02 | 1.0772E+03 | -2.5089E+03 | 3.7531E+03 | -3.2544E+03 | 1.236E+03 |
| 6 | -2.1154 | 1.576E-01 | -2.3519E+00 | 8.6479E+00 | -1.9254E+01 | 2.627E+01 | -2.0085E+01 | 6.5059E+00 | -2.332E-02 | -5.3823E-02 |
| 7 | -10.1716 | -1.6758E-01 | 1.3433E+00 | -8.0516E+00 | 4.7254E+01 | -1.8796E+02 | 5.2316E+02 | -1.0352E+03 | 1.4082E+03 | -1.2346E+03 |
| 8 | -1.6027 | 7.3165E-01 | -3.8818E+00 | 1.2496E+01 | -3.0344E+01 | 5.8647E+01 | -9.291E+01 | 1.2186E+02 | -1.2177E+02 | 8.1604E+01 |
| 9 | -0.9053 | -6.7912E-01 | 1.3025E+00 | -4.0068E+00 | 9.7517E+00 | -1.6604E+01 | 1.9854E+01 | -1.6839E+01 | 1.015E+01 | -4.3096E+00 |
| 10 | -4.2948 | -5.7499E-02 | -3.0428E-01 | 8.0661E-01 | -1.2485E+00 | 1.3715E+00 | -1.1178E+00 | 6.798E-01 | -3.0537E-01 | 9.9228E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.96 | mm | 0.00784 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table prints 0.3989 for the last distance. There the rays do not meet: they come together
  0.3481 behind the last surface, and that distance is used here. The printed one may belong to
  another focus setting or be a misprint.
- The patent rounds the indices to two decimals, so the focal length that follows from the table
  (1.958 mm) can differ a little from the printed one.
