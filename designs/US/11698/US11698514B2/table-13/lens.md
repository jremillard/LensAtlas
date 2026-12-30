# Miniature camera lens, 6 elements, 5.98 mm, f/2.19

- lens: US11698514B2/table-13
- source: US11698514B2
- example: Table 13, TABLE-US-00013 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.98
- f_number: 2.19
- half_field_deg: 23.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Imaging lens assembly".
It has 6 elements and 12 aspheric surfaces. The focal length is 5.98 mm at f/2.19, with a half field
of 23.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.6412 behind surface 1, as printed in the patent.
- F-number 2.19 (focal length divided by entrance pupil diameter).
- Half field: 23.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.5531 | 1.1442 | 1.55 / 56.1 | element 1, asphere |
| 2 | -10.9986 | 0.1104 | air | asphere |
| 3 | -8.3527 | 0.24 | 1.67 / 19.4 | element 2, asphere |
| 4 | 4.0748 | 0.5984 | air | asphere |
| 5 | -5.7170 | 0.2941 | 1.67 / 20.4 | element 3, asphere |
| 6 | -2.5544 | 0.0667 | air | asphere |
| 7 | -4.5801 | 0.24 | 1.55 / 56.1 | element 4, asphere |
| 8 | 5.6005 | 0.6264 | air | asphere |
| 9 | -8.0695 | 0.2898 | 1.55 / 56.1 | element 5, asphere |
| 10 | -19.9501 | 0.6051 | air | asphere |
| 11 | -11.1327 | 0.5117 | 1.64 / 23.5 | element 6, asphere |
| 12 | 23.4816 | 0.0607 | air | asphere |
| 13 | infinity | 0.11 | 1.52 / 64.2 | filter or cover glass |
| 14 | infinity | 0.5425 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.309 | 1.2064E-02 | -2.3066E-02 | 7.5528E-02 | -1.2074E-01 | 1.1723E-01 | -6.8011E-02 | 2.2406E-02 | -3.4885E-03 | 9.2461E-05 |
| 2 | 24.138 | -1.8586E-02 | 1.7122E-01 | -4.0224E-01 | 6.7915E-01 | -8.4238E-01 | 7.1215E-01 | -3.8216E-01 | 1.1655E-01 | -1.5278E-02 |
| 3 | -38.9364 | -1.0213E-01 | 3.3903E-01 | -5.7088E-01 | 5.9634E-01 | -3.7577E-01 | 1.1601E-01 | 5.8059E-03 | -1.4069E-02 | 2.7139E-03 |
| 4 | -68.5657 | 1.7436E-02 | 1.1608E-01 | -5.2045E-01 | 1.6002E+00 | -3.3622E+00 | 4.4298E+00 | -3.4659E+00 | 1.4664E+00 | -2.588E-01 |
| 5 | -18.0815 | -9.9404E-02 | 1.4704E-01 | -9.873E-01 | 4.4286E+00 | -1.544E+01 | 3.3019E+01 | -4.2243E+01 | 2.958E+01 | -8.6886E+00 |
| 6 | -66.744 | -5.232E-01 | 2.7086E+00 | -9.9999E+00 | 2.7096E+01 | -5.2412E+01 | 6.8873E+01 | -5.8648E+01 | 2.9191E+01 | -6.4039E+00 |
| 7 | -62.2993 | -4.0376E-01 | 1.6583E+00 | -5.2381E+00 | 1.2769E+01 | -2.1662E+01 | 2.511E+01 | -1.9885E+01 | 9.8057E+00 | -2.2167E+00 |
| 8 | -11.704 | -2.6585E-01 | 6.8727E-01 | -1.7255E+00 | 3.9107E+00 | -6.1224E+00 | 6.4944E+00 | -4.5461E+00 | 1.8837E+00 | -3.4487E-01 |
| 9 | 0 | -3.6387E-03 | -5.0244E-02 | 1.4338E-01 | -2.7238E-01 | 3.3637E-01 | -2.4255E-01 | 9.9292E-02 | -2.1492E-02 | 1.9156E-03 |
| 10 | 0 | 1.0297E-02 | -9.4899E-03 | 1.5875E-02 | -3.1458E-02 | 3.2716E-02 | -1.7649E-02 | 4.9627E-03 | -6.6777E-04 | 3.1063E-05 |
| 11 | 5.1088 | -8.8299E-02 | 7.2275E-02 | -3.6305E-02 | 1.0838E-02 | -8.5299E-04 | -8.0173E-04 | 3.4491E-04 | -5.5916E-05 | 3.3106E-06 |
| 12 | 0 | -1.3377E-01 | 1.0832E-01 | -9.0773E-02 | 6.0064E-02 | -2.8263E-02 | 8.8736E-03 | -1.7581E-03 | 1.9701E-04 | -9.357E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.98 | mm | 0.232 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.545 for 1.55 / 56.1,
  1.644 for 1.64 / 23.5, 1.671 for 1.67 / 19.4, 1.667 for 1.67 / 20.4 the focal length is 5.954 mm
  and the rays meet; with the printed ones it is 5.764 mm. These finer indices are those of common
  plastics and glasses with the same Abbe number, our choice.
