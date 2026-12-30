# Miniature camera lens, 10 elements, 7.25 mm

- lens: US12124008B2/table-19
- source: US12124008B2
- example: Table 19, TABLE-US-00019 in text.md
- type: miniature camera lens
- elements: 10
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.25
- half_field_deg: 40.55
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICS CO., LTD. from the patent "Optical imaging lens
assembly". It has 10 elements and 19 aspheric surfaces. The focal length is 7.25 mm, with a half
field of 40.55 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.7455 behind surface 1, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 40.55 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.5699 | 0.9079 | 1.55 / 56.1 | element 1, asphere |
| 2 | 9.0554 | 0.0974 | air | asphere |
| 3 | 18.4674 | 0.3085 | 1.67 / 20.4 | element 2, asphere |
| 4 | 20.7317 | 0.04 | air | asphere |
| 5 | 8.8775 | 0.28 | 1.68 / 19.2 | element 3, asphere |
| 6 | 5.1433 | 0.3904 | air | asphere |
| 7 | 200.0000 | 0.5546 | 1.55 / 56.1 | element 4, asphere |
| 8 | -8.9572 | 0.1729 | air | asphere |
| 9 | -8.0215 | 0.34 | 1.67 / 20.4 | element 5, asphere |
| 10 | -69.8013 | 0.1519 | air | asphere |
| 11 | 27.1944 | 0.3601 | 1.65 / 23.5 | element 6, asphere |
| 12 | 113.5889 | 0.15 | air | asphere |
| 13 | -6.6898 | 0.3616 | 1.65 / 23.5 | element 7, conic |
| 14 | -6.1649 | 0.1 | air | asphere |
| 15 | -23.4326 | 0.3601 | 1.65 / 23.5 | element 8, asphere |
| 16 | -20.0836 | 0.4768 | air | asphere |
| 17 | 8.6606 | 0.6638 | 1.55 / 56.1 | element 9, asphere |
| 18 | -65.6884 | 1.0577 | air | asphere |
| 19 | -17.2185 | 0.6154 | 1.54 / 55.7 | element 10, asphere |
| 20 | 3.3181 | 0.5699 | air | asphere |
| 21 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 22 | infinity | 0.3092 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.2901 | 1.0092E-02 | 1.348E-04 | 8.1332E-04 | -8.2605E-04 | 6.3674E-04 | -3.2302E-04 | 9.857E-05 | -1.6107E-05 | 1.0387E-06 |
| 2 | -2.094 | -4.512E-03 | -5.8083E-04 | 4.5818E-03 | -5.4516E-03 | 4.0894E-03 | -2.0454E-03 | 6.7715E-04 | -1.355E-04 | 1.2178E-05 |
| 3 | 89.5853 | 1.4537E-03 | -2.2694E-04 | 7.042E-04 | 9.0835E-04 | -2.1059E-03 | 1.5266E-03 | -5.1988E-04 | 7.632E-05 | -2.7439E-06 |
| 4 | 83.1814 | 1.2584E-02 | -1.6723E-02 | 2.066E-02 | -1.6692E-02 | 6.2923E-03 | 3.6161E-04 | -1.141E-03 | 3.43E-04 | -3.1655E-05 |
| 5 | 6.1739 | -8.4992E-03 | -7.4976E-03 | 9.4548E-03 | 7.2321E-04 | -9.8124E-03 | 9.9202E-03 | -4.6292E-03 | 1.0517E-03 | -9.2826E-05 |
| 6 | -2.115 | -7.4879E-03 | -4.6441E-03 | 2.7022E-02 | -4.5068E-02 | 4.8271E-02 | -3.23E-02 | 1.3284E-02 | -3.0575E-03 | 3.0198E-04 |
| 7 | 95.7783 | -1.1416E-02 | 1.0035E-02 | -3.3036E-02 | 4.8424E-02 | -4.4153E-02 | 2.5376E-02 | -8.8397E-03 | 1.7262E-03 | -1.4725E-04 |
| 8 | 0.7405 | -5.01E-03 | -2.3796E-02 | 3.3669E-02 | -3.8939E-02 | 2.9152E-02 | -1.3981E-02 | 4.2634E-03 | -7.5604E-04 | 5.7308E-05 |
| 9 | -4.5899 | -1.5552E-02 | -2.4999E-02 | 2.5944E-02 | -2.2628E-02 | 1.4139E-02 | -6.6487E-03 | 2.3927E-03 | -5.7179E-04 | 6.1994E-05 |
| 10 | 14.9999 | -2.6204E-02 | -1.9285E-03 | -6.6611E-03 | 1.1645E-02 | -1.0493E-02 | 5.4393E-03 | -1.6398E-03 | 2.687E-04 | -1.83E-05 |
| 11 | 86.9364 | -5.0835E-02 | 2.9813E-02 | -4.0446E-02 | 3.78E-02 | -2.3801E-02 | 9.9936E-03 | -2.7877E-03 | 5.1008E-04 | -5.6358E-05 |
| 12 | 90 | -4.2394E-02 | 2.2055E-02 | -2.1236E-02 | 1.5093E-02 | -7.0228E-03 | 2.1704E-03 | -4.332E-04 | 5.3513E-05 | -3.792E-06 |
| 13 | 2.713 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 14 | -3.1583 | 5.7981E-03 | -1.2486E-02 | 1.0089E-02 | -3.8875E-03 | 8.1108E-04 | -9.0078E-05 | 3.8766E-06 | 1.443E-07 | -1.5156E-08 |
| 15 | 42.4107 | 6.685E-03 | -1.3932E-02 | 8.2351E-03 | -2.4143E-03 | 3.7082E-04 | -2.5367E-05 | -2.2479E-07 | 1.286E-07 | -5.1339E-09 |
| 16 | 38.9026 | 2.857E-03 | -5.5282E-03 | 2.7772E-03 | -6.6487E-04 | 6.8942E-05 | 7.7357E-07 | -8.601E-07 | 7.4398E-08 | -2.1239E-09 |
| 17 | 4.0078 | -1.3784E-02 | -1.5918E-03 | 3.2003E-04 | 1.9775E-04 | -1.2241E-04 | 3.3432E-05 | -5.724E-06 | 6.4294E-07 | -4.5204E-08 |
| 18 | 82.4714 | -5.4428E-03 | -3.1355E-04 | -4.7961E-04 | 2.6021E-04 | -5.3475E-05 | 5.7778E-06 | -3.4607E-07 | 1.0869E-08 | -1.3972E-10 |
| 19 | 4.2027 | -5.7061E-02 | 2.0197E-02 | -5.3079E-03 | 9.4596E-04 | -9.6038E-05 | 3.0321E-06 | 5.1112E-07 | -8.0982E-08 | 5.815E-09 |
| 20 | -12.7359 | -2.949E-02 | 1.0507E-02 | -2.7355E-03 | 5.0975E-04 | -6.8342E-05 | 6.6339E-06 | -4.6759E-07 | 2.3837E-08 | -8.6706E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.25 | mm | 0.121 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.535 for 1.54 / 55.7,
  1.546 for 1.55 / 56.1, 1.646 for 1.65 / 23.5, 1.667 for 1.67 / 20.4, 1.678 for 1.68 / 19.2 the
  focal length is 7.251 mm and the rays meet; with the printed ones it is 7.14 mm. These finer
  indices are those of common plastics and glasses with the same Abbe number, our choice.
