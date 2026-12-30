# Miniature camera lens, 8 elements, 6.64 mm, f/1.72

- lens: US11579406B2/table-9
- source: US11579406B2
- example: Table 9, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.64
- f_number: 1.72
- half_field_deg: 41
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Optical imaging lens
assembly". It has 8 elements and 16 aspheric surfaces. The focal length is 6.64 mm at f/1.72, with a
half field of 41 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.7662 behind surface 1, as printed in the patent.
- F-number 1.72 (focal length divided by entrance pupil diameter).
- Half field: 41 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.6696 | 0.7373 | 1.55 / 56.1 | element 1, asphere |
| 2 | 6.2688 | 0.0897 | air | asphere |
| 3 | 6.0809 | 0.4559 | 1.55 / 56.1 | element 2, asphere |
| 4 | 13.2429 | 0.0651 | air | asphere |
| 5 | 15.0497 | 0.24 | 1.67 / 19.2 | element 3, asphere |
| 6 | 5.3832 | 0.2545 | air | asphere |
| 7 | 7.8522 | 0.3138 | 1.65 / 23.5 | element 4, asphere |
| 8 | 10.3699 | 0.4996 | air | asphere |
| 9 | -21.7664 | 0.5506 | 1.55 / 56.1 | element 5, asphere |
| 10 | -39.2174 | 0.4401 | air | asphere |
| 11 | 4.1782 | 0.444 | 1.67 / 20.4 | element 6, asphere |
| 12 | 4.3181 | 0.5487 | air | asphere |
| 13 | 9.8751 | 0.6146 | 1.55 / 56.1 | element 7, asphere |
| 14 | -5.8292 | 0.9063 | air | asphere |
| 15 | -5.4607 | 0.5686 | 1.54 / 55.9 | element 8, asphere |
| 16 | 4.1465 | 0.2906 | air | asphere |
| 17 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 18 | infinity | 0.5707 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.3527 | -3.2878E-03 | 5.6168E-04 | -1.7265E-03 | 1.317E-03 | -6.4062E-04 | 1.712E-04 | -2.4452E-05 | 1.5906E-06 | -7.8433E-08 | 0 | 0 | 0 | 0 | 0 |
| 2 | 0 | 4.902E-03 | -9.4183E-03 | 1.0704E-02 | -1.0763E-02 | 7.9573E-03 | -3.8014E-03 | 1.1034E-03 | -1.7553E-04 | 1.1604E-05 | 0 | 0 | 0 | 0 | 0 |
| 3 | 0 | 7.363E-03 | -1.0171E-02 | 5.7187E-03 | -2.8786E-03 | 1.7515E-03 | -9.4033E-04 | 3.2328E-04 | -5.837E-05 | 4.1439E-06 | 0 | 0 | 0 | 0 | 0 |
| 4 | 2.5686 | -5.8422E-03 | -2.1854E-02 | 2.7199E-02 | -1.592E-02 | 4.2427E-03 | 6.8278E-05 | -3.3762E-04 | 7.9379E-05 | -6.2355E-06 | 0 | 0 | 0 | 0 | 0 |
| 5 | 62.3429 | -1.0234E-02 | -1.5137E-02 | 3.5045E-02 | -2.9303E-02 | 1.3558E-02 | -3.5648E-03 | 4.8731E-04 | -2.1093E-05 | -1.4881E-06 | 0 | 0 | 0 | 0 | 0 |
| 6 | 1.0767 | -1.9291E-03 | -2.2917E-03 | 1.5791E-02 | -1.5114E-02 | 5.3825E-03 | 1.0422E-03 | -1.5991E-03 | 5.3892E-04 | -6.2283E-05 | 0 | 0 | 0 | 0 | 0 |
| 7 | 0.8793 | -1.1746E-02 | 4.1227E-03 | -2.715E-02 | 5.1298E-02 | -5.6648E-02 | 3.8022E-02 | -1.5188E-02 | 3.3449E-03 | -3.1156E-04 | 0 | 0 | 0 | 0 | 0 |
| 8 | 11.3785 | -8.9248E-03 | 1.433E-03 | -9.12E-03 | 1.1819E-02 | -8.6856E-03 | 3.7907E-03 | -8.4706E-04 | 8.3373E-05 | -2.3319E-06 | 0 | 0 | 0 | 0 | 0 |
| 9 | 25.4305 | -2.2234E-02 | 1.4127E-02 | -2.9409E-02 | 3.6563E-02 | -3.1339E-02 | 1.7499E-02 | -6.0612E-03 | 1.1868E-03 | -9.9849E-05 | 0 | 0 | 0 | 0 | 0 |
| 10 | 0 | -3.84E-02 | 1.7106E-02 | -1.2906E-02 | 7.2503E-03 | -3.6483E-03 | 1.4533E-03 | -3.9064E-04 | 6.1377E-05 | -4.1502E-06 | 0 | 0 | 0 | 0 | 0 |
| 11 | 0 | -5.0542E-02 | 1.0966E-02 | -1.116E-03 | 1.5722E-04 | -4.4606E-04 | 2.1387E-04 | -4.5171E-05 | 4.6268E-06 | -1.8638E-07 | 0 | 0 | 0 | 0 | 0 |
| 12 | -16.7945 | -1.5624E-02 | -1.061E-02 | 1.0261E-02 | -4.2196E-03 | 9.5272E-04 | -1.2609E-04 | 9.5771E-06 | -3.7191E-07 | 5.2387E-09 | 0 | 0 | 0 | 0 | 0 |
| 13 | 0 | 1.9438E-02 | -1.5858E-02 | 5.5371E-03 | -1.3355E-03 | 2.0045E-04 | -1.8947E-05 | 1.1529E-06 | -4.2377E-08 | 7.1178E-10 | 0 | 0 | 0 | 0 | 0 |
| 14 | 0 | 4.2466E-02 | -1.2822E-02 | 3.1464E-03 | -7.251E-04 | 1.136E-04 | -1.0858E-05 | 6.1302E-07 | -1.8833E-08 | 2.4232E-10 | 0 | 0 | 0 | 0 | 0 |
| 15 | 0 | -1.4615E-02 | -4.1033E-03 | 5.5692E-03 | -2.3631E-03 | 5.8346E-04 | -9.4043E-05 | 1.0456E-05 | -8.2615E-07 | 4.6943E-08 | -1.9107E-09 | 5.4485E-11 | -1.0356E-12 | 1.18E-14 | -6.1055E-17 |
| 16 | -1 | -4.0515E-02 | 8.7241E-03 | -1.4409E-03 | 1.8861E-04 | -2.7013E-05 | 4.2554E-06 | -5.437E-07 | 4.8963E-08 | -3.0287E-09 | 1.2782E-10 | -3.6122E-12 | 6.5276E-14 | -6.802E-16 | 3.0993E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.64 | mm | 0.167 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.544 for 1.54 / 55.9,
  1.545 for 1.55 / 56.1, 1.646 for 1.65 / 23.5, 1.667 for 1.67 / 20.4 the focal length is 6.643 mm
  and the rays meet; with the printed ones it is 6.486 mm. These finer indices are those of common
  plastics and glasses with the same Abbe number, our choice.
