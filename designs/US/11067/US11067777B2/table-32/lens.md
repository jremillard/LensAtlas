# Miniature camera lens, 7 elements, 1.87 mm, f/2.03

- lens: US11067777B2/table-32
- source: US11067777B2
- example: Table 32, TABLE-US-00032 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.87
- f_number: 2.03
- half_field_deg: 86.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging system".
It has 7 elements and 14 aspheric surfaces. The focal length is 1.87 mm at f/2.03, with a half field
of 86.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number 2.03 (focal length divided by entrance pupil diameter).
- Half field: 86.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.3574 | 0.23 | 1.54 / 55.7 | element 1, asphere |
| 2 | 1.4979 | 2.4057 | air | asphere |
| 3 | 3.8068 | 0.4173 | 1.55 / 64.1 | element 2, asphere |
| 4 | -13.5796 | 0.2265 | air | asphere |
| 5 | -9.8386 | 0.23 | 1.67 / 20.4 | element 3, asphere |
| 6 | 64.9639 | 0.0532 | air | asphere |
| 7 | infinity | 0.03 | air | stop |
| 8 | 2.2389 | 0.6387 | 1.55 / 64.1 | element 4, asphere |
| 9 | -2.9651 | 0.6314 | air | asphere |
| 10 | -3.0530 | 0.23 | 1.67 / 20.4 | element 5, asphere |
| 11 | -8.4690 | 0.03 | air | asphere |
| 12 | 5.9080 | 0.6887 | 1.54 / 55.7 | element 6, asphere |
| 13 | -3.8343 | 0.8435 | air | asphere |
| 14 | -1.6268 | 0.23 | 1.67 / 20.4 | element 7, asphere |
| 15 | -9.7519 | 0.315 | air | asphere |
| 16 | infinity | 0 | air |  |
| 17 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 9.7054 | -5.4199E-03 | 1.1027E-04 | 1.4261E-05 | -6.8889E-07 | -3.565E-08 |
| 2 | -0.2084 | 9.1565E-03 | -2.1396E-03 | 3.2976E-03 | -9.2671E-04 | 2.1724E-05 |
| 3 | -0.1139 | -5.0586E-03 | -5.7481E-03 | -6.0383E-03 | 1.0614E-03 | 0 |
| 4 | 99 | -1.2572E-02 | -1.7189E-02 | -2.2371E-03 | 1.9264E-03 | 0 |
| 5 | 87.5501 | -2.0381E-02 | -2.1096E-02 | -1.7564E-02 | 4.1104E-03 | 0 |
| 6 | 99 | 7.9778E-03 | -1.1287E-02 | -1.6064E-02 | -8.6357E-03 | 0 |
| 8 | 0.1069 | 2.1498E-03 | 3.2918E-03 | -4.8934E-03 | 3.7284E-03 | 0 |
| 9 | 2.0534 | -2.1155E-02 | 1.1055E-02 | 1.8651E-02 | -1.8335E-03 | 0 |
| 10 | 2.7855 | -1.5923E-02 | 7.3649E-03 | 1.0735E-02 | 1.0233E-03 | 0 |
| 11 | -99 | 2.4082E-02 | 1.6938E-02 | 1.4995E-03 | 2.0482E-03 | 0 |
| 12 | 14.7 | -1.2715E-02 | -5.0993E-03 | 7.2678E-04 | 7.5279E-04 | 0 |
| 13 | 4.9284 | -2.2718E-02 | 2.1163E-04 | 5.3046E-04 | -4.7744E-04 | 0 |
| 14 | 0.3438 | -3.469E-02 | 3.1185E-03 | -1.893E-03 | 2.2183E-03 | 0 |
| 15 | 23.4751 | -3.595E-02 | 6.1441E-03 | -6.3764E-05 | -5.0009E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.87 | mm | 0.0445 | printed | TABLE-US-00032 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives 2.5 mm as image height at the edge of the field.
- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals, so the focal length that follows from the table
  (1.832 mm) can differ a little from the printed one.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  none, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16.
