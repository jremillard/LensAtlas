# Miniature camera lens, 6 elements, 6.7 mm

- lens: US11650398B2/table-19
- source: US11650398B2
- example: Table 19, TABLE-US-00019 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.7
- half_field_deg: 28.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Camera lens assembly".
It has 6 elements and 12 aspheric surfaces. The focal length is 6.7 mm, with a half field of 28.1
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
- Half field: 28.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.8867 | 0.3428 | 1.55 / 56.1 | element 1, asphere |
| 2 | 4.0056 | 0.12 | air | asphere |
| 3 | 2.3492 | 0.8019 | 1.55 / 56.1 | element 2, asphere |
| 4 | 29.0000 | 0.0794 | air | asphere |
| 5 | 10.1688 | 0.342 | 1.67 / 20.4 | element 3, asphere |
| 6 | 3.0973 | 0.3063 | air | asphere |
| 7 | infinity | 0.449 | air |  |
| 8 | 13.5935 | 0.2375 | 1.55 / 56.1 | element 4, asphere |
| 9 | 13.5306 | 0.9583 | air | asphere |
| 10 | -9.2421 | 0.5031 | 1.67 / 20.4 | element 5, asphere |
| 11 | -4.3464 | 0.6382 | air | asphere |
| 12 | 11.7275 | 0.2382 | 1.55 / 56.1 | element 6, asphere |
| 13 | 2.3361 | 0.9697 | air | asphere |
| 14 | infinity | 0.3 | 1.52 / 64.2 | filter or cover glass |
| 15 | infinity | 0.3137 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -7.7064E-03 | -2.0985E-02 | 4.1162E-02 | -5.0015E-02 | 3.9821E-02 | -2.037E-02 | 6.5429E-03 | -1.215E-03 | 9.8471E-05 |
| 2 | 0 | 1.7609E-03 | -8.0174E-02 | 2.1402E-01 | -3.1601E-01 | 2.9518E-01 | -1.7604E-01 | 6.5258E-02 | -1.3738E-02 | 1.2503E-03 |
| 3 | -0.0238 | 1.1884E-02 | -6.5454E-02 | 1.9409E-01 | -3.1801E-01 | 3.2631E-01 | -2.1431E-01 | 8.7128E-02 | -1.9839E-02 | 1.9026E-03 |
| 4 | 30.464 | -3.6068E-02 | 4.5398E-02 | -2.6959E-03 | -6.7545E-02 | 7.3381E-02 | -2.6988E-02 | -1.4338E-03 | 3.0867E-03 | -5.2483E-04 |
| 5 | 26.5021 | -3.4603E-02 | 5.017E-02 | 8.2024E-02 | -2.7003E-01 | 3.1763E-01 | -1.9078E-01 | 5.7824E-02 | -6.9931E-03 | 0 |
| 6 | 3.5249 | -1.8533E-02 | 9.0708E-02 | -2.9446E-01 | 1.0304E+00 | -2.2208E+00 | 2.8664E+00 | -2.1651E+00 | 8.8411E-01 | -1.5101E-01 |
| 8 | 58.3798 | -9.7428E-02 | 7.904E-02 | -2.1929E-01 | 7.4537E-01 | -1.4733E+00 | 1.8122E+00 | -1.3443E+00 | 5.4948E-01 | -9.5146E-02 |
| 9 | 99 | -9.8766E-02 | 4.8952E-02 | -5.6607E-02 | 1.5178E-01 | -2.2688E-01 | 2.1961E-01 | -1.2867E-01 | 4.1252E-02 | -5.5901E-03 |
| 10 | 31.8577 | -1.7164E-02 | -6.6507E-02 | 6.1465E-02 | -5.1453E-02 | 3.1127E-02 | -1.4905E-02 | 4.7543E-03 | -7.9624E-04 | 5.1325E-05 |
| 11 | 0 | 7.7467E-03 | -6.4993E-02 | 5.4764E-02 | -3.5824E-02 | 1.6554E-02 | -5.6175E-03 | 1.2506E-03 | -1.5291E-04 | 7.6159E-06 |
| 12 | 24.8736 | -2.139E-01 | 9.5417E-02 | -2.4395E-02 | 3.3849E-03 | -6.7107E-04 | 2.0778E-04 | -3.4559E-05 | 2.624E-06 | -7.4453E-08 |
| 13 | -13.6528 | -1.3788E-01 | 6.6863E-02 | -2.0785E-02 | 4.0377E-03 | -5.0761E-04 | 3.9282E-05 | -1.732E-06 | 3.7892E-08 | -2.8392E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.7 | mm | 0.101 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.546 for 1.55 / 56.1,
  1.667 for 1.67 / 20.4 the focal length is 6.707 mm and the rays meet; with the printed ones it is
  6.608 mm. These finer indices are those of common plastics and glasses with the same Abbe number,
  our choice.
