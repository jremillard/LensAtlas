# Miniature camera lens, 8 elements, 6.55 mm, f/1.7

- lens: US11782242B2/table-11
- source: US11782242B2
- example: Table 11, TABLE-US-00011 in text.md
- type: miniature camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.55
- f_number: 1.7
- half_field_deg: 42.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging lens
assembly". It has 8 elements and 16 aspheric surfaces. The focal length is 6.55 mm at f/1.7, with a
half field of 42.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.7462 behind surface 1, as printed in the patent.
- F-number 1.7 (focal length divided by entrance pupil diameter).
- Half field: 42.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.8330 | 0.9374 | 1.55 / 56.1 | element 1, asphere |
| 2 | 11.3811 | 0.1479 | air | asphere |
| 3 | 5.5445 | 0.25 | 1.68 / 19.2 | element 2, asphere |
| 4 | 3.6837 | 0.2769 | air | asphere |
| 5 | 10.5121 | 0.3344 | 1.55 / 56.1 | element 3, asphere |
| 6 | 12.0210 | 0.2553 | air | asphere |
| 7 | 550.0000 | 0.6762 | 1.57 / 37.3 | element 4, asphere |
| 8 | -11.5138 | 0.1756 | air | asphere |
| 9 | -14.8262 | 0.3 | 1.68 / 19.2 | element 5, asphere |
| 10 | -117.0183 | 0.5225 | air | asphere |
| 11 | 29.9571 | 0.4898 | 1.57 / 37.3 | element 6, asphere |
| 12 | 68.1325 | 0.4958 | air | asphere |
| 13 | 3.4423 | 0.6937 | 1.55 / 56.1 | element 7, asphere |
| 14 | 32.3103 | 0.9653 | air | asphere |
| 15 | -3.6177 | 0.5004 | 1.54 / 55.7 | element 8, asphere |
| 16 | 6.1990 | 0.159 | air | asphere |
| 17 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 18 | infinity | 0.6433 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.0025 | 2.1484E-04 | 1.509E-03 | -2.8097E-03 | 3.1981E-03 | -2.1877E-03 | 9.1164E-04 | -2.2648E-04 | 3.0706E-05 | -1.7493E-06 |
| 2 | -0.7588 | -9.2518E-03 | 6.0243E-03 | -3.528E-03 | 1.6793E-03 | -4.7886E-04 | 1.2743E-05 | 3.6735E-05 | -1.0314E-05 | 9.2E-07 |
| 3 | 0.286 | -2.3214E-02 | 8.8873E-03 | 4.2642E-04 | -4.2701E-03 | 4.0521E-03 | -2.1125E-03 | 6.5074E-04 | -1.1008E-04 | 7.9129E-06 |
| 4 | 0.1904 | -1.5177E-02 | 8.4464E-03 | -3.5266E-03 | 1.8498E-03 | -9.616E-04 | 5.036E-04 | -2.3234E-04 | 7.0313E-05 | -9.107E-06 |
| 5 | -29.5081 | -2.9146E-04 | -2.7409E-04 | -8.123E-04 | 3.2162E-03 | -4.2951E-03 | 3.2468E-03 | -1.373E-03 | 3.1267E-04 | -2.9805E-05 |
| 6 | 0 | -6.9282E-03 | -1.2245E-03 | -1.3793E-03 | 3.4335E-03 | -3.3826E-03 | 1.8838E-03 | -5.615E-04 | 8.3862E-05 | -4.5465E-06 |
| 7 | 0 | -9.358E-03 | -1.2026E-02 | 1.6438E-02 | -2.3778E-02 | 2.132E-02 | -1.2259E-02 | 4.3103E-03 | -8.397E-04 | 6.861E-05 |
| 8 | 0 | 2.767E-03 | -4.1227E-02 | 4.3872E-02 | -3.5788E-02 | 1.981E-02 | -7.3591E-03 | 1.7774E-03 | -2.5346E-04 | 1.6209E-05 |
| 9 | 0 | -1.8453E-03 | -5.2415E-02 | 4.1776E-02 | -2.0409E-02 | 5.5323E-03 | -2.4773E-04 | -2.8951E-04 | 7.6164E-05 | -6.1133E-06 |
| 10 | 0 | -4.199E-03 | -3.0448E-02 | 2.2031E-02 | -9.9984E-03 | 3.1051E-03 | -6.1008E-04 | 6.3976E-05 | -1.9332E-06 | -1.1211E-07 |
| 11 | 0 | -1.1396E-02 | 5.8736E-03 | -4.031E-03 | 1.7174E-03 | -5.3167E-04 | 1.1107E-04 | -1.4733E-05 | 1.1175E-06 | -3.6371E-08 |
| 12 | 0 | -4.5565E-02 | 1.7588E-02 | -5.7639E-03 | 1.6162E-03 | -3.6496E-04 | 5.8037E-05 | -5.7478E-06 | 3.1313E-07 | -7.1461E-09 |
| 13 | -10.1302 | 7.691E-03 | -7.6966E-03 | 1.9994E-03 | -5.5665E-04 | 1.1501E-04 | -1.5331E-05 | 1.2506E-06 | -5.5873E-08 | 1.0346E-09 |
| 14 | 0 | 2.6552E-02 | -9.3269E-03 | 1.1625E-03 | -6.3165E-05 | -2.6534E-06 | 7.8557E-07 | -6.2392E-08 | 2.3129E-09 | -3.3639E-11 |
| 15 | -2.2805 | -9.1636E-03 | 9.9404E-04 | 1.4372E-04 | -3.1904E-05 | 2.6298E-06 | -1.2096E-07 | 3.2881E-09 | -4.9619E-11 | 3.1991E-13 |
| 16 | 0 | -2.3976E-02 | 4.3027E-03 | -6.8345E-04 | 7.8043E-05 | -5.9914E-06 | 2.9662E-07 | -9.0628E-09 | 1.5584E-10 | -1.1574E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.55 | mm | 0.0895 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.535 for 1.54 / 55.7,
  1.546 for 1.55 / 56.1, 1.567 for 1.57 / 37.3, 1.678 for 1.68 / 19.2 the focal length is 6.557 mm
  and the rays meet; with the printed ones it is 6.47 mm. These finer indices are those of common
  plastics and glasses with the same Abbe number, our choice.
