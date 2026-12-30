# Miniature camera lens, 6 elements, 4.57 mm

- lens: US11886039B2/table-1
- source: US11886039B2
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.57
- half_field_deg: 40.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Optical imaging lens
group". It has 6 elements and 12 aspheric surfaces. The focal length is 4.57 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.4436 behind surface 1, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 40.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.3660 | 0.6985 | 1.55 / 56.1 | element 1, asphere |
| 2 | 5.1444 | 0.0951 | air | asphere |
| 3 | -38.2483 | 0.2725 | 1.67 / 20.4 | element 2, asphere |
| 4 | 7.1036 | 0.1937 | air | asphere |
| 5 | 7.7629 | 0.28 | 1.55 / 56.1 | element 3, asphere |
| 6 | 6.5756 | 0.2257 | air | asphere |
| 7 | -10.5877 | 0.299 | 1.65 / 23.5 | element 4, asphere |
| 8 | -6.9500 | 0.6097 | air | asphere |
| 9 | 7.9887 | 0.464 | 1.67 / 20.4 | element 5, asphere |
| 10 | 14.0827 | 0.6203 | air | asphere |
| 11 | -2.3773 | 0.55 | 1.54 / 55.7 | element 6, asphere |
| 12 | 61.4451 | 0.1495 | air | asphere |
| 13 | infinity | 0.11 | 1.52 / 64.2 | filter or cover glass |
| 14 | infinity | 0.266 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.0052 | -8.35E-03 | 1.1026E-01 | -6.9197E-01 | 2.4816E+00 | -5.4173E+00 | 7.3074E+00 | -5.9735E+00 | 2.7134E+00 | -5.3011E-01 |
| 2 | 0 | -7.78E-02 | 1.7922E-01 | -6.9534E-01 | 1.6663E+00 | -1.9136E+00 | -1.5589E-01 | 2.8819E+00 | -2.8577E+00 | 9.1663E-01 |
| 3 | 17.982 | -4.121E-02 | 9.834E-02 | 5.1509E-01 | -3.2478E+00 | 1.0033E+01 | -1.8508E+01 | 2.043E+01 | -1.2375E+01 | 3.1534E+00 |
| 4 | 7.974 | -2.098E-02 | 5.0136E-01 | -2.7444E+00 | 1.5053E+01 | -5.3903E+01 | 1.2145E+02 | -1.6519E+02 | 1.239E+02 | -3.9085E+01 |
| 5 | -4.4768 | -2.0202E-01 | 3.3617E-01 | -1.6836E+00 | 6.7484E+00 | -1.8856E+01 | 3.3553E+01 | -3.5691E+01 | 2.0146E+01 | -4.3045E+00 |
| 6 | -0.757 | -1.7958E-01 | 2.9551E-01 | -1.5876E+00 | 6.0703E+00 | -1.5444E+01 | 2.4636E+01 | -2.3728E+01 | 1.2565E+01 | -2.7788E+00 |
| 7 | 85.762 | -1.3207E-01 | 7.0415E-02 | 6.3512E-02 | -7.4845E-01 | 2.6013E+00 | -5.0099E+00 | 5.4352E+00 | -3.1518E+00 | 7.5759E-01 |
| 8 | -97.8682 | -1.5162E-01 | 8.0239E-02 | 6.6547E-02 | -2.4494E-01 | 4.1685E-01 | -3.8949E-01 | 1.9735E-01 | -5.13E-02 | 5.383E-03 |
| 9 | 7.1754 | -1.0637E-01 | -2.241E-02 | -1.739E-02 | 4.4904E-02 | -3.594E-02 | 1.7387E-02 | -4.98E-03 | 7.57E-04 | -4.7E-05 |
| 10 | 16.7975 | -3.23E-02 | -5.271E-02 | 3.4669E-02 | -1.203E-02 | 1.947E-03 | 2.64E-04 | -2E-04 | 3.96E-05 | -2.7E-06 |
| 11 | -11.007 | -7.399E-02 | 5.6457E-02 | -2.622E-02 | 7.491E-03 | -1.33E-03 | 1.5E-04 | -1E-05 | 4.17E-07 | -7.3E-09 |
| 12 | 9.003 | -4.022E-02 | 3.809E-03 | 5.904E-03 | -3.26E-03 | 8.05E-04 | -1.2E-04 | 9.94E-06 | -4.8E-07 | 1.01E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.57 | mm | 0.0659 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.535 for 1.54 / 55.7,
  1.546 for 1.55 / 56.1, 1.646 for 1.65 / 23.5, 1.667 for 1.67 / 20.4 the focal length is 4.577 mm
  and the rays meet; with the printed ones it is 4.512 mm. These finer indices are those of common
  plastics and glasses with the same Abbe number, our choice.
