# Miniature camera lens, 7 elements, 1.53 mm, f/1.65

- lens: US11067777B2/table-38
- source: US11067777B2
- example: Table 38, TABLE-US-00038 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.53
- f_number: 1.65
- half_field_deg: 86.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging system".
It has 7 elements and 14 aspheric surfaces. The focal length is 1.53 mm at f/1.65, with a half field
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
- F-number 1.65 (focal length divided by entrance pupil diameter).
- Half field: 86.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.3732 | 0.23 | 1.54 / 55.7 | element 1, asphere |
| 2 | 1.3375 | 2.6653 | air | asphere |
| 3 | 3.7314 | 0.4494 | 1.55 / 64.1 | element 2, asphere |
| 4 | -13.6479 | 0.139 | air | asphere |
| 5 | -9.7481 | 0.2311 | 1.67 / 20.4 | element 3, asphere |
| 6 | -98.9223 | 0.03 | air | asphere |
| 7 | infinity | 0.03 | air | stop |
| 8 | 1.9757 | 0.7516 | 1.55 / 64.1 | element 4, asphere |
| 9 | -3.3591 | 0.5191 | air | asphere |
| 10 | -2.7015 | 0.23 | 1.67 / 20.4 | element 5, asphere |
| 11 | -8.8471 | 0.03 | air | asphere |
| 12 | 3.6013 | 0.7573 | 1.54 / 55.7 | element 6, asphere |
| 13 | -3.1983 | 0.5924 | air | asphere |
| 14 | -1.5786 | 0.23 | 1.67 / 20.4 | element 7, asphere |
| 15 | -15.0769 | 0.315 | air | asphere |
| 16 | infinity | 0 | air |  |
| 17 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 10.1745 | -6.3789E-03 | 1.5045E-04 | 1.4213E-05 | -1.1805E-06 | -3.565E-08 |
| 2 | -0.4009 | 1.2035E-02 | -2.5635E-04 | 2.7848E-03 | -7.5484E-04 | 2.1724E-05 |
| 3 | -0.5211 | -5.9908E-03 | -9.1088E-03 | 3.7383E-04 | -3.9659E-03 | 0 |
| 4 | 99 | -2.0379E-02 | -2.6846E-02 | -4.5651E-03 | 1.0251E-03 | 0 |
| 5 | 78.3377 | -1.6836E-02 | -4.0364E-02 | -2.5443E-02 | 5.4934E-03 | 0 |
| 6 | 81.2315 | 1.2301E-02 | -1.9881E-02 | -2.5969E-02 | 1.7722E-03 | 0 |
| 8 | 0.0019 | -7.1609E-04 | 3.7505E-03 | -5.7594E-03 | 3.6934E-03 | 0 |
| 9 | 3.3953 | -4.0445E-02 | 2.0714E-02 | 2.338E-02 | -6.8733E-03 | 0 |
| 10 | 3.2821 | -2.2683E-02 | 2.1567E-02 | 2.1964E-02 | -5.3806E-03 | 0 |
| 11 | -99 | 3.4756E-02 | 2.2651E-02 | 4.9562E-03 | 1.2608E-04 | 0 |
| 12 | 5.2445 | -2.8312E-02 | -6.9522E-03 | 1.7892E-03 | -7.4743E-04 | 0 |
| 13 | 3.9827 | -2.9499E-02 | 5.625E-03 | -5.5859E-04 | -1.2155E-03 | 0 |
| 14 | 0.445 | -3.3467E-02 | 3.4902E-03 | -9.6743E-04 | 2.6331E-03 | 0 |
| 15 | 75.1981 | -2.6879E-02 | 5.9465E-03 | 3.493E-06 | -1.7788E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.53 | mm | 0.0293 | printed | TABLE-US-00038 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives 2.14 mm as image height at the edge of the field.
- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.535 for 1.54 / 55.7 the focal length is
  1.518 mm and the rays meet; with the printed ones it is 1.507 mm. These finer indices are those of
  common plastics and glasses with the same Abbe number, our choice.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  none, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16.
