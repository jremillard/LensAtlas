# Miniature camera lens, 6 elements, 3.98 mm, f/2.34

- lens: US12461430B2/table-7
- source: US12461430B2
- example: Table 7, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.98
- f_number: 2.34
- half_field_deg: 36
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optics Co., Ltd from the patent "Optical imaging lens
group". It has 6 elements and 12 aspheric surfaces. The focal length is 3.98 mm at f/2.34, with a
half field of 36 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.2689 behind surface 1, as printed in the patent.
- F-number 2.34 (focal length divided by entrance pupil diameter).
- Half field: 36 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.3742 | 0.4908 | 1.55 / 56.1 | element 1, asphere |
| 2 | 15.8644 | 0.1607 | air | asphere |
| 3 | -6.8755 | 0.23 | 1.67 / 20.4 | element 2, asphere |
| 4 | 9.9807 | 0.3959 | air | asphere |
| 5 | -8.4844 | 0.3325 | 1.64 / 23.5 | element 3, asphere |
| 6 | -17.5613 | 0.4 | air | asphere |
| 7 | -2.2426 | 0.58 | 1.55 / 56.1 | element 4, asphere |
| 8 | -0.9091 | 0.06 | air | asphere |
| 9 | 74.8991 | 0.41 | 1.55 / 56.1 | element 5, asphere |
| 10 | -7.1842 | 0.0829 | air | asphere |
| 11 | -1.5932 | 0.43 | 1.54 / 55.8 | element 6, asphere |
| 12 | 3.0199 | 0.5258 | air | asphere |
| 13 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 14 | infinity | 0.5341 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.0074 | -3.8124E-03 | -4.0536E-03 | -1.6862E-03 | -4.8782E-04 | -1.5085E-04 | -2.7802E-05 | -1.4428E-05 | -1.0355E-07 | -3.3779E-06 |
| 2 | 90 | -1.6132E-02 | -4.8945E-03 | -1.1293E-03 | -2.1444E-04 | -7.7737E-05 | -6.5722E-05 | -5.9534E-05 | -5.491E-05 | -4.4354E-05 |
| 3 | 9.152 | 4.3423E-02 | 2.998E-03 | 7.5809E-04 | 2.3997E-04 | 4.6166E-05 | 1.6359E-05 | 1.1465E-05 | 1.1769E-05 | 1.285E-05 |
| 4 | -90 | 3.5703E-02 | 2.2862E-03 | 3.3699E-04 | 3.8816E-05 | 4.7382E-06 | -1.6383E-05 | -3.1138E-07 | -7.5406E-06 | 1.0616E-06 |
| 5 | 88.9701 | -1.1512E-01 | -3.6802E-03 | -1.2295E-04 | -2.0678E-05 | -2.6415E-05 | -5.8959E-06 | -1.9578E-05 | 5.8511E-06 | -6.3647E-06 |
| 6 | -90 | -1.392E-01 | 3.8114E-03 | 2.2628E-03 | 7.5209E-05 | 1.4699E-04 | -1.7081E-05 | 4.2878E-06 | -1.4785E-06 | -6.8419E-07 |
| 7 | -24.6372 | -6.3761E-02 | 2.6516E-02 | -7.8205E-03 | -9.5786E-04 | 1.485E-03 | -1.2105E-04 | 3.1662E-05 | 9.745E-08 | -1.2193E-06 |
| 8 | -1.0833 | 7.8381E-01 | -6.3912E-02 | -7.3406E-03 | -5.6085E-03 | 8.1283E-03 | -4.2558E-03 | 2.0157E-03 | 2.9146E-05 | 9.4987E-04 |
| 9 | 90 | -4.3042E-01 | 7.7505E-02 | -1.4891E-02 | 8.3824E-03 | -8.2498E-04 | -1.2451E-03 | 1.4659E-03 | -1.9894E-03 | 1.0686E-03 |
| 10 | 12.631 | -2.0988E-01 | 1.3077E-01 | -2.8844E-02 | 9.7391E-03 | 5.9807E-04 | 2.026E-04 | -7.5642E-04 | -1.2243E-03 | 5.7743E-04 |
| 11 | -29.2451 | -1.8482E-02 | 1.4198E-01 | -5.7202E-02 | 5.8015E-03 | 5.6017E-03 | -8.2008E-03 | 5.1109E-03 | -9.7492E-04 | -7.3773E-04 |
| 12 | -0.4793 | -1.9995E+00 | 3.4512E-01 | -8.2659E-03 | -6.5087E-03 | 2.7422E-02 | -7.4687E-03 | 7.5221E-03 | -1.1668E-02 | 5.6433E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.98 | mm | 0.0691 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.535 for 1.54 / 55.8,
  1.545 for 1.55 / 56.1, 1.639 for 1.64 / 23.5, 1.667 for 1.67 / 20.4 the focal length is 3.982 mm
  and the rays meet; with the printed ones it is 3.919 mm. These finer indices are those of common
  plastics and glasses with the same Abbe number, our choice.
- The aspheric terms fall off so slowly with the power that they seem to be meant for a height
  divided by a normalization radius, or for another form of polynomial. The patent does not tell a
  radius. With the terms as printed the rays near the axis meet, but not those of the field.
