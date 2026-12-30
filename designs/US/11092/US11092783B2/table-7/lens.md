# Miniature camera lens, 7 elements, 1.49 mm, f/2.29

- lens: US11092783B2/table-7
- source: US11092783B2
- example: Table 7, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.49
- f_number: 2.29
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging system".
It has 7 elements and 14 aspheric surfaces. The focal length is 1.49 mm at f/2.29.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- F-number 2.29 (focal length divided by entrance pupil diameter).
- Field: image heights up to 1.8.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.4296 | 0.2 | 1.55 / 56.1 | element 1, asphere |
| 2 | 0.5680 | 0.8212 | air | asphere |
| 3 | -3.2551 | 0.2 | 1.67 / 20.3 | element 2, asphere |
| 4 | -302.1691 | 0.03 | air | asphere |
| 5 | 1.5932 | 0.2142 | 1.67 / 20.3 | element 3, asphere |
| 6 | 2.7460 | 0.03 | air | asphere |
| 7 | 1.0667 | 0.7 | 1.55 / 56.1 | element 4, asphere |
| 8 | -1.4159 | -0.1129 | air | asphere |
| 9 | infinity | 0.2309 | air | stop |
| 10 | 4.7336 | 0.2 | 1.67 / 20.3 | element 5, asphere |
| 11 | 1.0777 | 0.0657 | air | asphere |
| 12 | 1.5432 | 0.2571 | 1.55 / 56.1 | element 6, asphere |
| 13 | 13.3150 | 0.5353 | air | asphere |
| 14 | 0.9909 | 0.2278 | 1.55 / 56.1 | element 7, asphere |
| 15 | 0.9333 | 0.4179 | air | asphere |
| 16 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 17 | infinity | 0.3728 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -4.3908 | -1.1656E-01 | 2.6945E-02 | 0 | 0 | 0 |
| 2 | -0.8427 | -1.6994E-02 | 2.0719E-01 | 0 | 0 | 0 |
| 3 | -10 | 1.9252E-01 | -5.6515E-01 | 1.1076E+00 | -9.4713E-01 | 0 |
| 4 | 0 | -7.5756E-01 | 1.3078E+00 | -1.2892E+00 | 4.1546E-01 | 0 |
| 5 | -10 | -3.4726E-01 | 1.8159E-01 | -4.9544E-01 | 2.696E-01 | 0 |
| 6 | -1.3014 | 3.5322E-01 | -1.1931E+00 | 1.195E+00 | 2.5795E-01 | 0 |
| 7 | -2.1637 | 1.481E-01 | -1.0011E-01 | 1.0023E-01 | 0 | 0 |
| 8 | -2.1941 | -2.59E-01 | 3.6044E-01 | -3.3334E-01 | 0 | 0 |
| 10 | -10 | -5.402E-01 | 9.0739E-01 | -5.5813E-01 | -1.6026E+00 | 0 |
| 11 | -9.3355 | 1.5608E-01 | -5.5465E-01 | 1.939E+00 | -1.942E+00 | 0 |
| 12 | -6.6567 | -6.9973E-02 | 1.5873E+00 | -5.6185E+00 | 1.0265E+01 | -8.0502E+00 |
| 13 | 0 | -9.8203E-03 | 1.3031E+00 | -2.208E+00 | 1.1246E+00 | 0 |
| 14 | -3.4437 | -3.1644E-01 | 1.9389E-01 | -6.2521E-02 | 8.4818E-03 | 0 |
| 15 | -3.0672 | -2.8951E-01 | 1.7221E-01 | -7.0473E-02 | 1.069E-02 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.49 | mm | 0.0309 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.546 for 1.55 / 56.1,
  1.667 for 1.67 / 20.3 the focal length is 1.488 mm and the rays meet; with the printed ones it is
  1.465 mm. These finer indices are those of common plastics and glasses with the same Abbe number,
  our choice.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  7, 8, none, 9, 10, 11, 12, 13, 14, 15, 16.
