# Miniature camera lens, 6 elements, 6.7 mm

- lens: US11650398B2/table-25
- source: US11650398B2
- example: Table 25, TABLE-US-00025 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.7
- half_field_deg: 28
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
- Half field: 28 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.8397 | 0.3428 | 1.55 / 56.1 | element 1, asphere |
| 2 | 3.9176 | 0.12 | air | asphere |
| 3 | 2.4518 | 0.8387 | 1.55 / 56.1 | element 2, asphere |
| 4 | -200.0000 | 0.0853 | air | asphere |
| 5 | 13.2789 | 0.342 | 1.67 / 20.4 | element 3, asphere |
| 6 | 3.2794 | 0.2854 | air | asphere |
| 7 | infinity | 0.4024 | air |  |
| 8 | 13.5935 | 0.2375 | 1.55 / 56.1 | element 4, asphere |
| 9 | 12.4699 | 0.9967 | air | asphere |
| 10 | -10.6660 | 0.5182 | 1.67 / 20.4 | element 5, asphere |
| 11 | -4.8688 | 0.495 | air | asphere |
| 12 | 11.0298 | 0.3 | 1.55 / 56.1 | element 6, asphere |
| 13 | 2.3399 | 1.0224 | air | asphere |
| 14 | infinity | 0.3 | 1.52 / 64.2 | filter or cover glass |
| 15 | infinity | 0.3137 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -9.403E-03 | -1.5071E-02 | 1.8818E-02 | -1.1005E-02 | 2.3323E-03 | 7.7412E-04 | -4.414E-04 | 3.5936E-05 | 4.6517E-06 |
| 2 | 0 | 1.3573E-03 | -7.8119E-02 | 1.8791E-01 | -2.4438E-01 | 2.0708E-01 | -1.17E-01 | 4.2931E-02 | -9.2598E-03 | 8.7933E-04 |
| 3 | 0.0167 | 1.0786E-02 | -6.2882E-02 | 1.6317E-01 | -2.2551E-01 | 1.9915E-01 | -1.1747E-01 | 4.4764E-02 | -9.8252E-03 | 9.1017E-04 |
| 4 | -99 | -3.4332E-02 | 4.4079E-02 | -3.0053E-03 | -6.398E-02 | 6.9775E-02 | -2.6114E-02 | -7.1114E-04 | 2.6219E-03 | -4.4993E-04 |
| 5 | 35.1386 | -3.3976E-02 | 5.0165E-02 | 8.945E-02 | -2.9579E-01 | 3.5696E-01 | -2.2025E-01 | 6.877E-02 | -8.6182E-03 | 0 |
| 6 | 3.3993 | -2.3344E-02 | 9.2273E-02 | -2.8524E-01 | 1.0105E+00 | -2.2339E+00 | 2.959E+00 | -2.284E+00 | 9.4906E-01 | -1.6437E-01 |
| 8 | 88.735 | -9.5738E-02 | 7.138E-02 | -1.914E-01 | 7.5794E-01 | -1.666E+00 | 2.2219E+00 | -1.7596E+00 | 7.5966E-01 | -1.3784E-01 |
| 9 | 97.4196 | -9.3307E-02 | 4.761E-02 | -3.404E-02 | 9.3504E-02 | -1.3162E-01 | 1.1707E-01 | -5.8861E-02 | 1.3741E-02 | -9.0524E-04 |
| 10 | 43.3904 | -1.8019E-02 | -7.2914E-02 | 8.7173E-02 | -9.1996E-02 | 6.7592E-02 | -3.4395E-02 | 1.0662E-02 | -1.7224E-03 | 1.0929E-04 |
| 11 | 0 | -1.0473E-03 | -6.9157E-02 | 7.3436E-02 | -5.722E-02 | 3.0449E-02 | -1.1074E-02 | 2.4941E-03 | -3.0258E-04 | 1.4944E-05 |
| 12 | 23.944 | -2.2409E-01 | 9.5105E-02 | -1.7741E-02 | -8.7567E-04 | 5.7216E-04 | 1.2151E-05 | -1.7586E-05 | 1.8685E-06 | -6.1232E-08 |
| 13 | -14.1796 | -1.3687E-01 | 6.7035E-02 | -2.062E-02 | 3.9112E-03 | -4.6689E-04 | 3.2255E-05 | -1.0963E-06 | 9.4727E-09 | 2.1247E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.7 | mm | 0.103 | printed | TABLE-US-00025 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.546 for 1.55 / 56.1,
  1.667 for 1.67 / 20.4 the focal length is 6.706 mm and the rays meet; with the printed ones it is
  6.607 mm. These finer indices are those of common plastics and glasses with the same Abbe number,
  our choice.
