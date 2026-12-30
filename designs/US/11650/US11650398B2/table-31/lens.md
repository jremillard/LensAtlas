# Miniature camera lens, 6 elements, 6.7 mm

- lens: US11650398B2/table-31
- source: US11650398B2
- example: Table 31, TABLE-US-00031 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.7
- half_field_deg: 27.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Camera lens assembly".
It has 6 elements and 12 aspheric surfaces. The focal length is 6.7 mm, with a half field of 28
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 27.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.7619 | 0.3428 | 1.55 / 56.1 | element 1, asphere |
| 2 | 3.8022 | 0.12 | air | asphere |
| 3 | 2.4850 | 0.816 | 1.55 / 56.1 | element 2, asphere |
| 4 | -355.7800 | 0.1257 | air | asphere |
| 5 | 39.4968 | 0.342 | 1.67 / 20.4 | element 3, asphere |
| 6 | 4.1641 | 0.2455 | air | asphere |
| 7 | infinity | 0.356 | air |  |
| 8 | 13.5935 | 0.2375 | 1.55 / 56.1 | element 4, asphere |
| 9 | 12.3527 | 1.1007 | air | asphere |
| 10 | -10.3090 | 0.5627 | 1.67 / 20.4 | element 5, asphere |
| 11 | -4.4624 | 0.4593 | air | asphere |
| 12 | -17577.9947 | 0.3 | 1.55 / 56.1 | element 6, asphere |
| 13 | 2.7216 | 0.9782 | air | asphere |
| 14 | infinity | 0.3 | 1.52 / 64.2 | filter or cover glass |
| 15 | infinity | 0.3137 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.0339E-02 | -8.2232E-03 | 4.6563E-04 | 1.5752E-02 | -2.1225E-02 | 1.334E-02 | -4.383E-03 | 7.0038E-04 | -4.1349E-05 |
| 2 | 0 | -2.791E-03 | -5.4665E-02 | 1.1854E-01 | -1.1962E-01 | 7.1072E-02 | -2.7301E-02 | 7.9844E-03 | -1.8605E-03 | 2.2321E-04 |
| 3 | 0.1114 | 6.5013E-03 | -4.7303E-02 | 1.177E-01 | -1.3289E-01 | 8.5232E-02 | -3.3621E-02 | 8.3096E-03 | -1.127E-03 | 2.5485E-05 |
| 4 | -97.24 | -3.515E-02 | 4.2823E-02 | -7.8214E-04 | -6.6352E-02 | 7.1328E-02 | -2.6726E-02 | -5.3704E-04 | 2.5838E-03 | -4.4822E-04 |
| 5 | 98.8687 | -3.4986E-02 | 6.1721E-02 | 7.7839E-02 | -3.0544E-01 | 3.9232E-01 | -2.5379E-01 | 8.2738E-02 | -1.0841E-02 | 0 |
| 6 | 4.8003 | -2.8109E-02 | 1.0929E-01 | -2.8754E-01 | 9.4161E-01 | -2.0556E+00 | 2.7413E+00 | -2.1358E+00 | 8.9444E-01 | -1.5587E-01 |
| 8 | 74.8142 | -9.6751E-02 | -5.0477E-02 | 5.4599E-01 | -1.6665E+00 | 3.2153E+00 | -3.8511E+00 | 2.7876E+00 | -1.1167E+00 | 1.8967E-01 |
| 9 | 93.9041 | -8.6343E-02 | -4.106E-02 | 3.9882E-01 | -1.0681E+00 | 1.7944E+00 | -1.8675E+00 | 1.1736E+00 | -4.0723E-01 | 5.9601E-02 |
| 10 | 36.7512 | -9.1515E-03 | -8.5604E-02 | 1.0646E-01 | -1.0203E-01 | 6.4297E-02 | -2.6696E-02 | 6.5601E-03 | -8.0026E-04 | 3.3501E-05 |
| 11 | 0 | 1.6579E-02 | -1.0069E-01 | 1.1402E-01 | -8.6122E-02 | 4.274E-02 | -1.4055E-02 | 2.8593E-03 | -3.1788E-04 | 1.4603E-05 |
| 12 | 6.87279854748E+07 | -1.9228E-01 | 6.2433E-02 | 1.5646E-02 | -1.9531E-02 | 6.3688E-03 | -1.0213E-03 | 8.7454E-05 | -3.7928E-06 | 6.4387E-08 |
| 13 | -17.5441 | -1.3814E-01 | 7.2057E-02 | -2.2426E-02 | 4.1323E-03 | -4.6226E-04 | 2.9161E-05 | -8.5677E-07 | 2.808E-09 | 2.5688E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.7 | mm | 0.102 | printed | TABLE-US-00031 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.546 for 1.55 / 56.1,
  1.667 for 1.67 / 20.4 the focal length is 6.707 mm and the rays meet; with the printed ones it is
  6.608 mm. These finer indices are those of common plastics and glasses with the same Abbe number,
  our choice.
