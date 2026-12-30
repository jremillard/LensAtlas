# Miniature camera lens, 5 elements, 8.15 mm, f/2.8

- lens: US12222471B2/table-9
- source: US12222471B2
- example: Table 9, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.15
- f_number: 2.8
- half_field_deg: 13.655
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It
has 5 elements and 10 aspheric surfaces. The focal length is 8.15 mm at f/2.8, with a half field of
13.655 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.501 behind surface 1, as printed in the patent.
- F-number 2.8 (focal length divided by entrance pupil diameter).
- Half field: 13.655 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.129 | 1.157 | 1.5444 / 55.82 | element 1, asphere |
| 2 | -12.940 | 0.441 | air | asphere |
| 3 | 5.175 | 0.108 | 1.6700 / 19.39 | element 2, asphere |
| 4 | 2.068 | 0.257 | air | asphere |
| 5 | -9.704 | 0.375 | 1.5444 / 55.82 | element 3, asphere |
| 6 | -173.971 | 2.112 | air | asphere |
| 7 | -4.817 | 0.792 | 1.6700 / 19.39 | element 4, asphere |
| 8 | -3.840 | 0.17 | air | asphere |
| 9 | -7.921 | 0.741 | 1.5444 / 55.82 | element 5, asphere |
| 10 | -31.085 | 0.295 | air | asphere |
| 11 | infinity | 0.248 | 1.5168 / 64.17 | filter or cover glass |
| 12 | infinity | 0.995 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.016233 | -7.6063E-04 | 7.8281E-04 | -1.4124E-03 | 2.474E-03 | -1.9226E-03 | 8.1474E-04 | -1.4452E-04 | -2.6396E-06 | 4.3056E-06 |
| 2 | -233.49 | 9.9852E-03 | 5.1268E-02 | -1.5042E-01 | 2.4839E-01 | -2.5303E-01 | 1.6202E-01 | -6.3079E-02 | 1.3627E-02 | -1.2478E-03 |
| 3 | -52.87 | -1.1069E-02 | 6.7461E-02 | -1.6582E-01 | 3.0293E-01 | -3.8009E-01 | 3.0688E-01 | -1.501E-01 | 4.0651E-02 | -4.8249E-03 |
| 4 | 1.7853 | -1.4066E-01 | 2.1724E-01 | -7.1418E-01 | 1.9976E+00 | -3.6236E+00 | 4.1544E+00 | -2.9123E+00 | 1.1394E+00 | -1.9177E-01 |
| 5 | 2.0582 | 4.6968E-02 | 5.7265E-02 | -1.1019E-03 | -4.6285E-02 | 1.1379E-01 | -1.3654E-01 | 8.7986E-02 | -2.9464E-02 | 4.0037E-03 |
| 6 | -1.2278E+06 | 8.3611E-02 | 4.1984E-02 | 3.7207E-02 | -1.8465E-01 | 3.3169E-01 | -3.6066E-01 | 2.3475E-01 | -8.462E-02 | 1.327E-02 |
| 7 | -22.599 | -3.2102E-02 | 5.2069E-02 | -7.5866E-02 | 5.8227E-02 | -2.6283E-02 | 7.242E-03 | -1.2018E-03 | 1.1089E-04 | -4.4398E-06 |
| 8 | 1.4847 | -9.3344E-02 | 1.2963E-01 | -1.0319E-01 | 4.9432E-02 | -1.4891E-02 | 2.8342E-03 | -3.2617E-04 | 2.0311E-05 | -5.1058E-07 |
| 9 | 3.9393 | -2.0183E-01 | 1.6659E-01 | -7.72E-02 | 1.9119E-02 | -2.0839E-03 | -6.9514E-05 | 4.3421E-05 | -4.2608E-06 | 1.4172E-07 |
| 10 | -8668.2 | -1.0147E-01 | 4.2578E-02 | -2.2826E-03 | -6.0325E-03 | 2.8413E-03 | -6.3804E-04 | 8.0605E-05 | -5.5186E-06 | 1.5989E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.15 | mm | 0.0326 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 13.655 deg | 2 | mm | 0.04 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  7, 8, 9, 10, 13, 14.
