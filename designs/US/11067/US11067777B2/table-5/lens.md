# Miniature camera lens, 7 elements, 1.58 mm, f/1.5

- lens: US11067777B2/table-5
- source: US11067777B2
- example: Table 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.58
- f_number: 1.5
- half_field_deg: 63.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging system".
It has 7 elements and 14 aspheric surfaces. The focal length is 1.58 mm at f/1.5, with a half field
of 63.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number 1.5 (focal length divided by entrance pupil diameter).
- Half field: 63.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.2840 | 0.25 | 1.54 / 55.7 | element 1, asphere |
| 2 | 1.0018 | 1.9759 | air | asphere |
| 3 | 1.8969 | 0.3309 | 1.55 / 64.1 | element 2, asphere |
| 4 | 2.9778 | 0.5992 | air | asphere |
| 5 | -5.2601 | 0.2503 | 1.67 / 20.4 | element 3, asphere |
| 6 | -10.1997 | 0.2799 | air | asphere |
| 7 | infinity | -0.2609 | air | stop |
| 8 | 2.1097 | 0.7087 | 1.55 / 64.1 | element 4, asphere |
| 9 | -2.8477 | 0.5805 | air | asphere |
| 10 | 2.8367 | 0.26 | 1.67 / 20.4 | element 5, asphere |
| 11 | 1.4789 | 0.0734 | air | asphere |
| 12 | 2.9668 | 0.9722 | 1.54 / 55.7 | element 6, asphere |
| 13 | -1.5244 | 0.3585 | air | asphere |
| 14 | -4.0843 | 0.25 | 1.67 / 20.4 | element 7, asphere |
| 15 | 3.4864 | 0.8714 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -13.6763 | 1.2501E-03 | -6.2308E-05 | -1.0524E-05 | 1.2716E-06 | -3.565E-08 |
| 2 | -0.8376 | -1.0663E-02 | 8.0913E-03 | 7.5665E-04 | -1.8033E-05 | 2.1724E-05 |
| 3 | 0.1944 | -3.7415E-03 | -1.1194E-02 | -2.5046E-03 | -3.1716E-03 | 0 |
| 4 | 0.7958 | 5.5208E-03 | -1.141E-02 | -1.4272E-02 | -5.7275E-04 | 0 |
| 5 | 15.3142 | -1.0212E-02 | -2.3035E-02 | -2.6152E-02 | 7.1125E-03 | 0 |
| 6 | -50.5391 | 1.0128E-02 | -1.872E-02 | -1.3517E-02 | 1.7694E-03 | 0 |
| 8 | 0.6743 | -7.569E-03 | 7.6177E-04 | 0 | 0 | 0 |
| 9 | 1.5449 | -3.0726E-02 | 3.6967E-02 | 6.2603E-03 | -3.9489E-03 | 0 |
| 10 | -39.4798 | -1.337E-01 | 3.502E-02 | -8.3975E-03 | -1.4111E-02 | 0 |
| 11 | -11.4086 | -7.2075E-02 | 5.9672E-02 | -1.7869E-02 | 1.9601E-03 | 0 |
| 12 | -46.389 | 9.7553E-04 | 1.1269E-02 | -1.9242E-03 | 1.9618E-04 | 0 |
| 13 | -3.6861 | -1.2489E-03 | -2.2765E-02 | -4.8102E-03 | 1.8235E-03 | 0 |
| 14 | 2.3846 | -3.3581E-02 | -5.9279E-02 | 9.6796E-03 | 9.7837E-05 | 0 |
| 15 | 0 | -1.0381E-01 | 1.4161E-02 | -9.0557E-04 | 1.0405E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.58 | mm | 0.0282 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 63.1 deg | 2.5 | mm | 0.05 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.535 for 1.54 / 55.7 the focal length is
  1.576 mm and the rays meet; with the printed ones it is 1.558 mm. These finer indices are those of
  common plastics and glasses with the same Abbe number, our choice.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  none, 7, 8, 9, 10, 11, 12, 13, 14.
