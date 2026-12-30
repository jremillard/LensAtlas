# Miniature camera lens, 10 elements, 7.29 mm

- lens: US12124008B2/table-7
- source: US12124008B2
- example: Table 7, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 10
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.29
- half_field_deg: 40.45
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICS CO., LTD. from the patent "Optical imaging lens
assembly". It has 10 elements and 19 aspheric surfaces. The focal length is 7.29 mm, with a half
field of 40.45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.7533 behind surface 1, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 40.45 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.5811 | 0.9135 | 1.55 / 56.1 | element 1, asphere |
| 2 | 9.3732 | 0.095 | air | asphere |
| 3 | 19.4470 | 0.28 | 1.67 / 20.4 | element 2, asphere |
| 4 | 17.0254 | 0.04 | air | asphere |
| 5 | 7.8811 | 0.28 | 1.68 / 19.2 | element 3, asphere |
| 6 | 5.1260 | 0.3842 | air | asphere |
| 7 | -200.0000 | 0.5717 | 1.55 / 56.1 | element 4, asphere |
| 8 | -8.5813 | 0.1812 | air | asphere |
| 9 | -7.5375 | 0.34 | 1.67 / 20.4 | element 5, asphere |
| 10 | -45.2579 | 0.1532 | air | asphere |
| 11 | 37.1016 | 0.36 | 1.65 / 23.5 | element 6, asphere |
| 12 | -310.4879 | 0.15 | air | asphere |
| 13 | -6.6981 | 0.36 | 1.65 / 23.5 | element 7, conic |
| 14 | -5.8563 | 0.1003 | air | asphere |
| 15 | -19.4739 | 0.36 | 1.65 / 23.5 | element 8, asphere |
| 16 | -22.3415 | 0.4863 | air | asphere |
| 17 | 8.4033 | 0.6637 | 1.55 / 56.1 | element 9, asphere |
| 18 | -52.7083 | 1.0581 | air | asphere |
| 19 | -17.0998 | 0.6165 | 1.54 / 55.7 | element 10, asphere |
| 20 | 3.4078 | 0.5849 | air | asphere |
| 21 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 22 | infinity | 0.3246 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.2986 | 9.9798E-03 | 2.6121E-04 | 8.1962E-04 | -9.2595E-04 | 6.9714E-04 | -3.2486E-04 | 8.9407E-05 | -1.3028E-05 | 7.2231E-07 |
| 2 | -2.4344 | -6.1756E-03 | 3.3297E-03 | -1.982E-03 | 2.4248E-03 | -1.95E-03 | 8.3438E-04 | -1.5234E-04 | -3.7341E-06 | 3.3583E-06 |
| 3 | 90 | 4.9291E-04 | 4.3174E-03 | -7.106E-03 | 1.0126E-02 | -9.2253E-03 | 5.0188E-03 | -1.5673E-03 | 2.5101E-04 | -1.5059E-05 |
| 4 | 79.7457 | 1.0676E-02 | -6.8436E-03 | -5.8306E-03 | 2.1792E-02 | -2.7396E-02 | 1.8589E-02 | -7.0926E-03 | 1.4149E-03 | -1.1335E-04 |
| 5 | 7.1151 | -8.3562E-03 | -3.035E-03 | -6.9858E-03 | 2.6953E-02 | -3.3392E-02 | 2.2681E-02 | -8.7118E-03 | 1.7581E-03 | -1.4361E-04 |
| 6 | -2.0438 | -7.9104E-03 | 2.0348E-03 | 5.0613E-03 | -7.9156E-03 | 1.0447E-02 | -8.4213E-03 | 4.1203E-03 | -1.0914E-03 | 1.2033E-04 |
| 7 | 95.7783 | -9.0204E-03 | -2.605E-03 | -2.1424E-03 | 4.0425E-03 | -4.6397E-03 | 3.4386E-03 | -1.4957E-03 | 3.812E-04 | -4.4714E-05 |
| 8 | -0.4811 | -7.4379E-03 | -1.3827E-02 | 1.2067E-02 | -1.138E-02 | 7.7049E-03 | -3.5907E-03 | 1.191E-03 | -2.4547E-04 | 2.0581E-05 |
| 9 | -4.4111 | -1.6084E-02 | -2.2287E-02 | 2.0964E-02 | -1.9304E-02 | 1.4038E-02 | -7.7207E-03 | 2.9965E-03 | -7.0759E-04 | 7.3101E-05 |
| 10 | 23.3314 | -2.59E-02 | -6.2841E-04 | -1.062E-02 | 1.6191E-02 | -1.3492E-02 | 6.6629E-03 | -1.9458E-03 | 3.1183E-04 | -2.0911E-05 |
| 11 | 90 | -4.9834E-02 | 2.5446E-02 | -3.3643E-02 | 3.1803E-02 | -2.0592E-02 | 8.9523E-03 | -2.6066E-03 | 5.0238E-04 | -5.8604E-05 |
| 12 | 90 | -4.1278E-02 | 1.8462E-02 | -1.6568E-02 | 1.1829E-02 | -5.6449E-03 | 1.7992E-03 | -3.6819E-04 | 4.6388E-05 | -3.3684E-06 |
| 13 | 2.7576 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 14 | -2.7978 | 4.6375E-03 | -1.024E-02 | 7.9726E-03 | -2.7243E-03 | 4.1075E-04 | -3.0876E-06 | -7.7285E-06 | 1.0153E-06 | -4.3428E-08 |
| 15 | 33.3796 | 7.7683E-03 | -1.4984E-02 | 9.5882E-03 | -3.1633E-03 | 5.9379E-04 | -6.4233E-05 | 3.7731E-06 | -9.7151E-08 | 2.8505E-10 |
| 16 | 42.0415 | 3.2994E-03 | -6.6244E-03 | 3.7988E-03 | -1.1235E-03 | 1.8523E-04 | -1.6845E-05 | 7.2123E-07 | -3.129E-09 | -5.2697E-10 |
| 17 | 3.8905 | -1.4299E-02 | -9.8837E-04 | -1.2412E-04 | 3.6876E-04 | -1.6308E-04 | 4.0061E-05 | -6.4994E-06 | 7.0734E-07 | -4.8774E-08 |
| 18 | 50.9911 | -5.3815E-03 | -1.9596E-04 | -6.0656E-04 | 3.0416E-04 | -6.122E-05 | 6.5545E-06 | -3.9071E-07 | 1.2233E-08 | -1.5685E-10 |
| 19 | 4.3764 | -5.7676E-02 | 2.079E-02 | -5.7361E-03 | 1.1228E-03 | -1.4015E-04 | 1.0195E-05 | -2.808E-07 | -2.0073E-08 | 2.5501E-09 |
| 20 | -12.1781 | -2.9665E-02 | 1.0522E-02 | -2.8047E-03 | 5.5007E-04 | -7.9354E-05 | 8.435E-06 | -6.6038E-07 | 3.7843E-08 | -1.5636E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.29 | mm | 0.118 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.535 for 1.54 / 55.7,
  1.546 for 1.55 / 56.1, 1.646 for 1.65 / 23.5, 1.667 for 1.67 / 20.4, 1.678 for 1.68 / 19.2 the
  focal length is 7.292 mm and the rays meet; with the printed ones it is 7.183 mm. These finer
  indices are those of common plastics and glasses with the same Abbe number, our choice.
