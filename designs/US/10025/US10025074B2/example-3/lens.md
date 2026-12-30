# Miniature camera lens, 6 elements, 4.093 mm, f/2.04

- lens: US10025074B2/example-3
- source: US10025074B2
- example: Example 3, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.093
- f_number: 2.04
- half_field_deg: 42.15
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by SONY CORPORATION from the patent "Imaging lens and imaging unit". It has
6 elements and 12 aspheric surfaces. The focal length is 4.093 mm at f/2.04, with a half field of
42.15 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.15 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.29 | air |  |
| 2 | infinity | -0.29 | air | stop |
| 3 | 1.708 | 0.5971 | 1.543 / 56 | element 1, asphere |
| 4 | 8.9786 | 0.0301 | air | asphere |
| 5 | 7.131 | 0.21 | 1.65 / 21.5 | element 2, asphere |
| 6 | 3.5792 | 0.3704 | air | asphere |
| 7 | -100 | 0.4041 | 1.543 / 56 | element 3, asphere |
| 8 | -9 | 0.1875 | air | asphere |
| 9 | -100 | 0.3035 | 1.635 / 23.9 | element 4, asphere |
| 10 | 6 | 0.315 | air | asphere |
| 11 | 4.7618 | 0.8564 | 1.534 / 55.64 | element 5, asphere |
| 12 | -5.0212 | 0.3803 | air | asphere |
| 13 | 2.2802 | 0.5171 | 1.534 / 55.64 | element 6, asphere |
| 14 | 1.0763 | 0.6223 | air | asphere |
| 15 | infinity | 0.11 | 1.514 / 51.4 |  |
| 16 | infinity | 0.21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0.3065 | 0 | -7.0582E-03 | 0 | 3.52526E-03 | 0 | -1.5387E-02 | 0 |
| 4 | 10 | 0 | -6.38476E-02 | 0 | 3.38013E-02 | 0 | 9.56132E-03 | 0 |
| 5 | -10 | 0 | -5.21529E-02 | 0 | 6.05544E-02 | 0 | -2.65002E-02 | 0 |
| 6 | -20 | 0 | 5.20935E-02 | 0 | 1.19997E-01 | 0 | -6.57786E-01 | 0 |
| 7 | -10 | 0 | -2.27788E-02 | 0 | -6.83264E-02 | 0 | 1.52911E-02 | 0 |
| 8 | 10 | 0 | -2.75904E-02 | 0 | -5.17803E-02 | 0 | 6.37321E-02 | 0 |
| 9 | -10 | -2.77597E-02 | -6.32365E-02 | -2.11496E-01 | 3.0527E-01 | 4.17223E-02 | -1.45897E-01 | -7.5429E-02 |
| 10 | 9.5075 | -1.76152E-02 | -2.18159E-01 | 7.56574E-02 | 4.7251E-02 | 1.68021E-02 | -2.48059E-02 | -5.29486E-03 |
| 11 | -10 | -5.49318E-02 | 4.95781E-02 | -1.02631E-01 | 2.57047E-02 | 2.50759E-02 | 1.37128E-03 | -1.15023E-02 |
| 12 | -10 | -1.18381E-01 | 7.63203E-02 | -1.37179E-02 | -3.31616E-02 | 1.10495E-02 | 1.24318E-02 | -1.18266E-03 |
| 13 | -0.447771547 | -1.24821E-01 | -3.62666E-01 | 1.62783E-01 | 3.58272E-02 | -5.33654E-03 | -1.14808E-02 | 4.55376E-04 |
| 14 | -4.924786173 | 5.67783E-04 | -1.8814E-01 | 1.03969E-01 | 2.75572E-02 | -3.83354E-02 | 8.41226E-03 | 1.97094E-04 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | 8.86155E-04 | 0 | 7.76848E-03 | 0 | -9.9278E-03 | 0 | 0 |
| 4 | -3.02009E-02 | 0 | 1.21634E-02 | 0 | -5.9645E-03 | 0 | 0 |
| 5 | 9.53445E-02 | 0 | -1.41543E-01 | 0 | 1.01738E-01 | 0 | -2.90373E-02 |
| 6 | 1.86966E+00 | 0 | -2.73399E+00 | 0 | 2.05418E+00 | 0 | -6.13772E-01 |
| 7 | 2.57048E-02 | 0 | -1.11962E-01 | 0 | 7.88946E-02 | 0 | -5.8657E-03 |
| 8 | -1.35951E-01 | 0 | 6.92637E-02 | 0 | 9.70527E-03 | 0 | -1.00568E-02 |
| 9 | 1.77049E-02 | 4.80121E-02 | 9.83497E-03 | 2.74373E-03 | 3.50386E-04 | -1.59145E-02 | -9.63336E-03 |
| 10 | -1.06246E-02 | 2.43855E-03 | 7.90291E-04 | 1.38992E-03 | 4.25899E-03 | 1.51617E-03 | -4.46098E-04 |
| 11 | -2.15309E-03 | 3.33468E-03 | -2.16573E-03 | 1.63743E-03 | -1.21665E-03 | 6.03104E-04 | 2.50447E-04 |
| 12 | -2.62945E-03 | -5.43922E-04 | -1.1046E-04 | 3.3177E-04 | 7.51857E-05 | -5.59552E-05 | -3.32761E-06 |
| 13 | 1.28684E-03 | 2.31832E-05 | -1.11033E-04 | 1.74808E-06 | 5.51252E-06 | -6.35391E-07 | 1.82722E-08 |
| 14 | 2.2075E-04 | 5.01621E-05 | -1.19023E-04 | -2.77411E-06 | 1.23503E-05 | -3.48938E-07 | -3.77619E-07 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | 0 | 0 | 0 | 0 |
| 4 | 0 | 0 | 0 | 0 |
| 5 | 0 | 0 | 0 | 0 |
| 6 | 0 | 0 | 0 | 0 |
| 7 | 0 | 0 | 0 | 0 |
| 8 | 0 | 0 | 0 | 0 |
| 9 | 7.45056E-03 | 1.0651E-02 | 6.16262E-03 | -9.63601E-03 |
| 10 | -1.20674E-03 | -8.94374E-04 | -4.75113E-05 | 3.78949E-04 |
| 11 | -5.83607E-05 | -1.59892E-04 | -1.71562E-05 | 3.7964E-05 |
| 12 | 1.36735E-06 | 9.16569E-07 | -1.33993E-07 | -4.42119E-08 |
| 13 | 2.56254E-09 | -1.23786E-09 | -3.81043E-10 | -7.32806E-11 |
| 14 | -4.44509E-09 | 3.45289E-11 | 4.13092E-10 | 2.34738E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.093 | mm | 0.0164 | printed | lens table of Example 3 in text.md |
| f_element2 | focal length of element 2 in air |  | -11.312 | mm | 0.0905 | printed | lens table of Example 3 in text.md |
| f_element4 | focal length of element 4 in air |  | -8.905 | mm | 0.0712 | printed | lens table of Example 3 in text.md |
| f_element6 | focal length of element 6 in air |  | -4.488 | mm | 0.0359 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The stop was added in the second check from the text of the patent. The table marks surface 2 as
  the stop (STO).
