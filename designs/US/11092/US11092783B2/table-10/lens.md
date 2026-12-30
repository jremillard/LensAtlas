# Miniature camera lens, 7 elements, 1.43 mm, f/2.39

- lens: US11092783B2/table-10
- source: US11092783B2
- example: Table 10, TABLE-US-00010 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.43
- f_number: 2.39
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging system".
It has 7 elements and 14 aspheric surfaces. The focal length is 1.43 mm at f/2.39.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- F-number 2.39 (focal length divided by entrance pupil diameter).
- Field: image heights up to 1.8.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.1986 | 0.2 | 1.55 / 56.1 | element 1, asphere |
| 2 | 0.5090 | 0.8262 | air | asphere |
| 3 | -4.2865 | 0.2508 | 1.67 / 20.3 | element 2, asphere |
| 4 | -279.9687 | 0.03 | air | asphere |
| 5 | 1.3539 | 0.2386 | 1.67 / 20.3 | element 3, asphere |
| 6 | 2.0189 | 0.03 | air | asphere |
| 7 | 1.1220 | 0.4165 | 1.55 / 56.1 | element 4, asphere |
| 8 | -1.5343 | -0.0829 | air | asphere |
| 9 | infinity | 0.2554 | air | stop |
| 10 | 31.0164 | 0.2 | 1.67 / 20.3 | element 5, asphere |
| 11 | 1.3733 | 0.0699 | air | asphere |
| 12 | 2.1987 | 0.3071 | 1.55 / 56.1 | element 6, asphere |
| 13 | -4.4774 | 0.5103 | air | asphere |
| 14 | 0.9574 | 0.2275 | 1.55 / 56.1 | element 7, asphere |
| 15 | 0.8934 | 0.4278 | air | asphere |
| 16 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 17 | infinity | 0.3827 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -3.9142 | -1.2148E-01 | 3.0469E-02 | 0 | 0 | 0 |
| 2 | -0.8996 | -3.9029E-02 | 3.2329E-01 | 0 | 0 | 0 |
| 3 | 0 | 6.8402E-02 | -3.1175E-01 | 4.1208E-01 | -2.9149E-01 | 0 |
| 4 | 0 | -8.4807E-01 | 1.5795E+00 | -1.8909E+00 | 1.1194E+00 | 0 |
| 5 | -10 | -2.0465E-01 | -7.8586E-01 | 1.2098E+00 | -1.0081E+00 | 0 |
| 6 | -9.2225 | 4.8573E-01 | -2.3392E+00 | 3.6263E+00 | -2.9735E+00 | 0 |
| 7 | -1.8066 | 1.5457E-01 | 2.9181E-02 | 2.2202E-01 | 0 | 0 |
| 8 | -4.9187 | -2.5289E-01 | 4.2498E-01 | 9.087E-02 | 0 | 0 |
| 10 | -10 | -2.7258E-01 | 2.5577E-01 | -3.0627E-01 | -2.0493E+00 | 0 |
| 11 | -10 | 1.3769E-01 | 4.8072E-02 | -4.7434E-01 | 7.5325E-01 | 0 |
| 12 | -3.6312 | -3.6038E-02 | 1.1432E+00 | -2.9295E+00 | 3.9103E+00 | -2.5112E+00 |
| 13 | -10 | 1.9185E-02 | 9.1504E-01 | -6.1013E-01 | -2.8246E-01 | 0 |
| 14 | -2.9887 | -3.3177E-01 | 1.9923E-01 | -6.2106E-02 | 3.7199E-03 | 0 |
| 15 | -2.726 | -2.9613E-01 | 1.6988E-01 | -6.2986E-02 | 6.6466E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.43 | mm | 0.03 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.546 for 1.55 / 56.1,
  1.667 for 1.67 / 20.3 the focal length is 1.427 mm and the rays meet; with the printed ones it is
  1.406 mm. These finer indices are those of common plastics and glasses with the same Abbe number,
  our choice.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  7, 8, none, 9, 10, 11, 12, 13, 14, 15, 16.
