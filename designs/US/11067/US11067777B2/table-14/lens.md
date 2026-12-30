# Miniature camera lens, 7 elements, 1.96 mm, f/1.88

- lens: US11067777B2/table-14
- source: US11067777B2
- example: Table 14, TABLE-US-00014 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.96
- f_number: 1.88
- half_field_deg: 69.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging system".
It has 7 elements and 14 aspheric surfaces. The focal length is 1.96 mm at f/1.88, with a half field
of 69.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number 1.88 (focal length divided by entrance pupil diameter).
- Half field: 69.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.3059 | 0.25 | 1.54 / 55.7 | element 1, asphere |
| 2 | 1.2033 | 2.0173 | air | asphere |
| 3 | 1.7220 | 0.3109 | 1.55 / 64.1 | element 2, asphere |
| 4 | 2.6292 | 0.3455 | air | asphere |
| 5 | -5.7791 | 0.239 | 1.67 / 20.4 | element 3, asphere |
| 6 | -11.8992 | 0.1853 | air | asphere |
| 7 | infinity | -0.1663 | air | stop |
| 8 | 2.3630 | 0.5899 | 1.55 / 64.1 | element 4, asphere |
| 9 | -2.7237 | 0.5613 | air | asphere |
| 10 | 4.6514 | 0.2626 | 1.67 / 20.4 | element 5, asphere |
| 11 | 2.5571 | 0.25 | air | asphere |
| 12 | 5.8634 | 1.1805 | 1.54 / 55.7 | element 6, asphere |
| 13 | -1.6491 | 0.3907 | air | asphere |
| 14 | -2.0075 | 0.25 | 1.67 / 20.4 | element 7, asphere |
| 15 | 7.5581 | 0.8333 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -19.9598 | 1.3013E-03 | -1.015E-04 | -1.7147E-05 | 1.843E-06 | -3.565E-08 |
| 2 | -0.7745 | -6.1944E-03 | 8.245E-03 | 2.0009E-04 | 2.784E-04 | 2.1724E-05 |
| 3 | 0.1275 | -6.2314E-03 | -8.4729E-03 | -2.9402E-04 | -1.0198E-02 | 0 |
| 4 | 0.9737 | 8.1083E-03 | -6.0864E-03 | -1.655E-02 | -1.0049E-02 | 0 |
| 5 | 11.2519 | -8.0627E-03 | -1.6659E-02 | -2.2009E-02 | 7.2314E-03 | 0 |
| 6 | -99 | 9.7102E-03 | -1.1795E-02 | 1.6332E-03 | -5.7846E-03 | 0 |
| 8 | 0.9178 | -5.1656E-03 | 5.1068E-03 | 0 | 0 | 0 |
| 9 | 1.2462 | -2.2658E-02 | 1.9385E-02 | 1.4603E-02 | -4.3979E-03 | 0 |
| 10 | -89.8161 | -1.1465E-01 | 3.0088E-02 | -1.7076E-02 | -8.6024E-03 | 0 |
| 11 | -21.5204 | -7.4125E-02 | 5.6391E-02 | -2.5243E-02 | 4.2959E-03 | 0 |
| 12 | -99 | -1.9645E-02 | 6.0441E-03 | 1.7482E-03 | -1.1726E-03 | 0 |
| 13 | -3.3309 | -9.5217E-03 | -1.2942E-02 | -7.4671E-06 | 4.7014E-04 | 0 |
| 14 | 0.1333 | -1.457E-03 | -3.4034E-02 | 1.0495E-02 | -6.922E-04 | 0 |
| 15 | 0 | -6.1307E-02 | 7.2252E-03 | -2.0812E-04 | -2.1416E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.96 | mm | 0.0355 | printed | TABLE-US-00014 or the text next to it |
| ih | image height of the chief ray, magnitude | 69.1 deg | 2.85 | mm | 0.057 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.535 for 1.54 / 55.7 the focal length is
  1.946 mm and the rays meet; with the printed ones it is 1.931 mm. These finer indices are those of
  common plastics and glasses with the same Abbe number, our choice.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  none, 7, 8, 9, 10, 11, 12, 13, 14.
