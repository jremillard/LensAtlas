# Miniature camera lens, 10 elements, 7.27 mm

- lens: US12124008B2/table-10
- source: US12124008B2
- example: Table 10, TABLE-US-00010 in text.md
- type: miniature camera lens
- elements: 10
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.27
- half_field_deg: 40.75
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICS CO., LTD. from the patent "Optical imaging lens
assembly". It has 10 elements and 19 aspheric surfaces. The focal length is 7.27 mm, with a half
field of 40.75 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.75 behind surface 1, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 40.75 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.5659 | 0.9049 | 1.55 / 56.1 | element 1, asphere |
| 2 | 8.9971 | 0.0975 | air | asphere |
| 3 | 18.2682 | 0.3108 | 1.67 / 20.4 | element 2, asphere |
| 4 | 20.7036 | 0.0403 | air | asphere |
| 5 | 8.8480 | 0.28 | 1.68 / 19.2 | element 3, asphere |
| 6 | 5.1212 | 0.3792 | air | asphere |
| 7 | 252.8101 | 0.5695 | 1.55 / 56.1 | element 4, asphere |
| 8 | -8.7839 | 0.1731 | air | asphere |
| 9 | -7.5677 | 0.34 | 1.67 / 20.4 | element 5, asphere |
| 10 | -47.9018 | 0.1547 | air | asphere |
| 11 | 36.8355 | 0.36 | 1.65 / 23.5 | element 6, asphere |
| 12 | -134.5105 | 0.15 | air | asphere |
| 13 | -6.4221 | 0.36 | 1.65 / 23.5 | element 7, conic |
| 14 | -6.1606 | 0.1 | air | asphere |
| 15 | -23.3352 | 0.36 | 1.65 / 23.5 | element 8, asphere |
| 16 | -19.9022 | 0.4791 | air | asphere |
| 17 | 8.7038 | 0.6607 | 1.55 / 56.1 | element 9, asphere |
| 18 | -67.9684 | 1.042 | air | asphere |
| 19 | -17.0664 | 0.6129 | 1.54 / 55.7 | element 10, asphere |
| 20 | 3.3968 | 0.5748 | air | asphere |
| 21 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 22 | infinity | 0.3145 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.2887 | 1.0016E-02 | 2.8294E-04 | 7.1752E-04 | -7.3725E-04 | 5.1354E-04 | -2.2398E-04 | 5.7397E-05 | -7.5723E-06 | 3.3455E-07 |
| 2 | -1.856 | -5.0041E-03 | 2.1493E-03 | -1.1425E-03 | 1.4817E-03 | -1.1355E-03 | 4.1194E-04 | -1.905E-05 | -2.7516E-05 | 5.1828E-06 |
| 3 | 89.8429 | 1.2102E-03 | 2.0615E-03 | -3.9676E-03 | 6.1681E-03 | -5.8989E-03 | 3.2926E-03 | -1.0287E-03 | 1.5797E-04 | -8.2439E-06 |
| 4 | 82.4176 | 1.1484E-02 | -9.8949E-03 | 5.0819E-03 | 3.3652E-03 | -9.8246E-03 | 8.5758E-03 | -3.7267E-03 | 8.0199E-04 | -6.6692E-05 |
| 5 | 6.3038 | -9.0966E-03 | -4.4005E-03 | 2.5449E-03 | 9.6687E-03 | -1.6979E-02 | 1.3534E-02 | -5.7563E-03 | 1.2518E-03 | -1.0831E-04 |
| 6 | -2.0901 | -8.9639E-03 | 2.3744E-03 | 7.457E-03 | -1.2254E-02 | 1.4435E-02 | -1.0569E-02 | 4.7998E-03 | -1.2129E-03 | 1.3062E-04 |
| 7 | 95.7783 | -8.609E-03 | -4.0339E-03 | 2.0513E-03 | -3.5835E-03 | 3.8305E-03 | -2.3953E-03 | 9.4661E-04 | -1.9007E-04 | 1.2434E-05 |
| 8 | 1.4868 | -7.1309E-03 | -1.4297E-02 | 1.2873E-02 | -1.2538E-02 | 8.3606E-03 | -3.7582E-03 | 1.2241E-03 | -2.5789E-04 | 2.274E-05 |
| 9 | -4.6879 | -1.6423E-02 | -2.2431E-02 | 2.4856E-02 | -2.6472E-02 | 2.086E-02 | -1.1772E-02 | 4.5222E-03 | -1.0392E-03 | 1.0428E-04 |
| 10 | 35.3836 | -2.77E-02 | 3.1189E-03 | -1.5085E-02 | 2.0209E-02 | -1.6038E-02 | 7.7088E-03 | -2.207E-03 | 3.4765E-04 | -2.2975E-05 |
| 11 | 90 | -5.0937E-02 | 3.1163E-02 | -4.3127E-02 | 4.0609E-02 | -2.5606E-02 | 1.0759E-02 | -3.0192E-03 | 5.604E-04 | -6.3226E-05 |
| 12 | -90 | -4.2571E-02 | 2.3154E-02 | -2.3175E-02 | 1.6805E-02 | -7.9175E-03 | 2.4661E-03 | -4.9582E-04 | 6.1861E-05 | -4.4471E-06 |
| 13 | 2.8752 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 14 | -3.2223 | 5.3577E-03 | -1.0404E-02 | 7.4107E-03 | -2.2005E-03 | 2.058E-04 | 3.9411E-05 | -1.2439E-05 | 1.2604E-06 | -4.7096E-08 |
| 15 | 40.6679 | 5.132E-03 | -9.8737E-03 | 4.3153E-03 | -4.5431E-04 | -1.9447E-04 | 7.261E-05 | -1.033E-05 | 7.016E-07 | -1.892E-08 |
| 16 | 39.0502 | 1.562E-03 | -2.7837E-03 | 6.2915E-04 | 2.0219E-04 | -1.3252E-04 | 2.871E-05 | -3.1385E-06 | 1.7491E-07 | -3.966E-09 |
| 17 | 3.9906 | -1.4309E-02 | -5.5225E-04 | -4.6692E-04 | 5.4481E-04 | -2.2585E-04 | 5.5383E-05 | -9.0154E-06 | 9.7833E-07 | -6.7034E-08 |
| 18 | 90 | -5.2383E-03 | -3.8588E-04 | -5.0813E-04 | 2.7831E-04 | -5.736E-05 | 6.218E-06 | -3.7429E-07 | 1.184E-08 | -1.5371E-10 |
| 19 | 4.272 | -5.8475E-02 | 2.1733E-02 | -6.1692E-03 | 1.235E-03 | -1.5884E-04 | 1.2331E-05 | -4.5468E-07 | -9.8126E-09 | 2.111E-09 |
| 20 | -12.4211 | -3.0443E-02 | 1.1188E-02 | -3.0677E-03 | 6.1503E-04 | -9.0342E-05 | 9.753E-06 | -7.7409E-07 | 4.4909E-08 | -1.8766E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.27 | mm | 0.127 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.535 for 1.54 / 55.7,
  1.546 for 1.55 / 56.1, 1.646 for 1.65 / 23.5, 1.667 for 1.67 / 20.4, 1.678 for 1.68 / 19.2 the
  focal length is 7.264 mm and the rays meet; with the printed ones it is 7.154 mm. These finer
  indices are those of common plastics and glasses with the same Abbe number, our choice.
