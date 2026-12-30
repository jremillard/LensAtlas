# Miniature camera lens, 6 elements, 5.99 mm

- lens: US11644649B2/table-23
- source: US11644649B2
- example: Table 23, TABLE-US-00023 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.99
- half_field_deg: 23.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 5.99 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 23.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.7101 | 0.8795 | 1.55 / 56.1 | element 1, asphere |
| 2 | -11.1846 | 0.0613 | air | asphere |
| 3 | -72.6932 | 0.21 | 1.67 / 20.4 | element 2, asphere |
| 4 | 3.3585 | 0.1979 | air | asphere |
| 5 | infinity | 0.0482 | air | stop |
| 6 | 3.0193 | 0.21 | 1.55 / 56.1 | element 3, asphere |
| 7 | 2.3218 | 0.3716 | air | asphere |
| 8 | -8.1780 | 0.3312 | 1.65 / 23.5 | element 4, asphere |
| 9 | -3.6506 | 0.9659 | air | asphere |
| 10 | -2.4857 | 0.2103 | 1.55 / 56.1 | element 5, asphere |
| 11 | -4.7599 | 0.9037 | air | asphere |
| 12 | -2.8586 | 0.3337 | 1.55 / 56.1 | element 6, asphere |
| 13 | -9.9392 | 0.2882 | air | asphere |
| 14 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 15 | infinity | 0.2884 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.0853 | -4.2841E-03 | 2.7589E-03 | -7.6036E-03 | 1.227E-02 | -1.0694E-02 | 4.2381E-03 | -6.9338E-04 |
| 2 | -100.9673 | -3.3007E-02 | 1.1977E-01 | -2.0877E-01 | 2.1753E-01 | -1.302E-01 | 4.1226E-02 | -5.3683E-03 |
| 3 | -93.15 | -5.5033E-02 | 1.3039E-01 | -2.386E-01 | 3.2599E-01 | -2.3204E-01 | 7.5475E-02 | -8.3331E-03 |
| 4 | 0.1245 | -1.962E-02 | -1.9359E-02 | 2.5681E-02 | 2.2384E-01 | -2.8262E-01 | 2.1826E-01 | -1.0568E-01 |
| 6 | -0.5707 | -1.89E-02 | -2.0146E-01 | 4.328E-01 | -1.8454E-01 | 3.0166E-01 | -4.24E-01 | 1.5049E-01 |
| 7 | 0.3145 | -1.9248E-02 | -1.5814E-01 | 2.1738E-01 | 5.0115E-01 | -1.1644E+00 | 1.277E+00 | -5.9426E-01 |
| 8 | -26.3178 | -1.0849E-02 | -3.3248E-02 | -1.6642E-01 | 4.6097E-01 | -5.407E-01 | 3.5146E-01 | -8.7642E-02 |
| 9 | 2.6764 | 5.4697E-03 | -4.7406E-02 | 3.9359E-03 | -5.0662E-02 | 1.5938E-01 | -1.6899E-01 | 6.2711E-02 |
| 10 | 3.092 | 3.7972E-02 | -1.9682E-01 | 1.4338E-01 | -9.6555E-02 | 6.4659E-02 | -4.4173E-02 | 2.033E-02 |
| 11 | 2.5408 | 6.65E-02 | -1.7803E-01 | 1.4917E-01 | -8.0808E-02 | 2.9231E-02 | -4.1771E-03 | -1.3647E-04 |
| 12 | -0.3286 | 1.3586E-03 | -6.02E-03 | 9.2154E-03 | -4.778E-03 | 1.478E-03 | -2.3766E-04 | 1.535E-05 |
| 13 | 3.8072 | -5.6417E-02 | 1.1684E-02 | -1.2552E-03 | -1.3165E-04 | 1.3276E-04 | -4.4857E-05 | 5.7347E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.99 | mm | 0.121 | printed | TABLE-US-00023 or the text next to it |
| ih | image height of the chief ray, magnitude | 23.2 deg | 2.62 | mm | 0.0262 | printed | text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.546 for 1.55 / 56.1,
  1.646 for 1.65 / 23.5, 1.667 for 1.67 / 20.4 the focal length is 5.991 mm and the rays meet; with
  the printed ones it is 5.88 mm. These finer indices are those of common plastics and glasses with
  the same Abbe number, our choice.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, none,
  5, 6, 7, 8, 9, 10, 11, 12, 13, 14.
