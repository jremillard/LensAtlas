# Camera lens, 5 elements, 16.85 mm

- lens: US12032137B2/table-5
- source: US12032137B2
- example: Table 5, TABLE-US-00005 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.85
- half_field_deg: 14.55
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by ZHEJIANG SUNNY OPTICS CO., LTD. from the patent "Optical imaging lens assembly". It
has 5 elements and 10 aspheric surfaces. The focal length is 16.85 mm, with a half field of 14.55
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.7381 behind surface 1, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 14.55 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.9951 | 1.7 | 1.54 / 56.1 | element 1, asphere |
| 2 | -16.0349 | 0.217 | air | asphere |
| 3 | -188.5885 | 0.6351 | 1.65 / 23.5 | element 2, asphere |
| 4 | 3.7890 | 0.83 | air | asphere |
| 5 | 7.6389 | 0.9859 | 1.68 / 19.2 | element 3, asphere |
| 6 | -12.7547 | 0.04 | air | asphere |
| 7 | 27.5911 | 1.0233 | 1.62 / 25.9 | element 4, asphere |
| 8 | 3.6817 | 2.5554 | air | asphere |
| 9 | 60.5517 | 0.8043 | 1.54 / 56.1 | element 5, asphere |
| 10 | -146.9888 | 6.3494 | air | asphere |
| 11 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 12 | infinity | 0.1703 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.2689 | 3.1066E-03 | 1.4995E-05 | 1.4642E-05 | -7.1013E-06 | 1.0394E-06 | 1.3816E-07 | -7.1223E-08 | 6.987E-09 | -2.0517E-10 |
| 2 | 4.2657 | 2.2119E-03 | 1.5488E-04 | -2.3707E-04 | 1.8983E-04 | -7.8489E-05 | 1.627E-05 | -1.7696E-06 | 9.6744E-08 | -2.0961E-09 |
| 3 | 1.8619 | -1.8755E-02 | 5.799E-03 | -5.6363E-04 | -4.8636E-05 | -7.5982E-06 | 9.1071E-06 | -1.631E-06 | 1.1572E-07 | -2.959E-09 |
| 4 | -1.5658 | -2.3834E-02 | 6.9938E-03 | -1.4318E-04 | -3.8188E-04 | 6.9137E-05 | 2.1439E-06 | -7.5724E-07 | -9.5703E-08 | 1.3462E-08 |
| 5 | -13.8508 | 4.7189E-03 | -2.8334E-03 | 2.1884E-03 | -1.4591E-03 | 6.348E-04 | -2.1596E-04 | 4.7583E-05 | -5.6538E-06 | 2.7329E-07 |
| 6 | 21.0162 | -1.4887E-02 | 2.0864E-02 | -1.7393E-02 | 9.7646E-03 | -4.0832E-03 | 1.1699E-03 | -2.09E-04 | 2.0783E-05 | -8.7866E-07 |
| 7 | 99 | -3.4053E-02 | 2.8382E-02 | -2.1207E-02 | 1.1769E-02 | -4.8061E-03 | 1.3612E-03 | -2.4202E-04 | 2.3844E-05 | -9.8932E-07 |
| 8 | 0.0845 | -1.2546E-02 | 5.3204E-03 | -1.2084E-03 | -9.0793E-05 | 5.1555E-04 | -3.4432E-04 | 1.1279E-04 | -1.8778E-05 | 1.2507E-06 |
| 9 | 99 | -7.5324E-03 | 9.8351E-05 | 1.2629E-04 | -7.0277E-05 | 3.3547E-05 | -1.1149E-05 | 2.3109E-06 | -2.5904E-07 | 1.1819E-08 |
| 10 | 99 | -7.375E-03 | -1.9509E-04 | 2.4336E-04 | -1.1956E-04 | 3.8064E-05 | -7.8616E-06 | 9.9044E-07 | -6.6491E-08 | 1.7018E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.85 | mm | 0.962 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.544 for 1.54 / 56.1,
  1.615 for 1.62 / 25.9, 1.646 for 1.65 / 23.5 the focal length is 16.83 mm and the rays meet; with
  the printed ones it is 17.76 mm. These finer indices are those of common plastics and glasses with
  the same Abbe number, our choice.
