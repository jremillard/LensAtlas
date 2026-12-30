# Miniature camera lens, 6 elements, 5.38 mm, f/1.86

- lens: US11668908B2/table-9
- source: US11668908B2
- example: Table 9, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.38
- f_number: 1.86
- half_field_deg: 39.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging system".
It has 6 elements and 12 aspheric surfaces. The focal length is 5.38 mm at f/1.86, with a half field
of 39.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.5915 behind surface 1, as printed in the patent.
- F-number 1.86 (focal length divided by entrance pupil diameter).
- Half field: 39.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.0523 | 0.897 | 1.55 / 56.1 | element 1, asphere |
| 2 | 10.7547 | 0.035 | air | asphere |
| 3 | 8.4315 | 0.4313 | 1.68 / 19.2 | element 2, asphere |
| 4 | 4.0972 | 0.4811 | air | asphere |
| 5 | -16.5347 | 0.4093 | 1.55 / 56.1 | element 3, asphere |
| 6 | -15.1661 | 0.1607 | air | asphere |
| 7 | -31.6432 | 0.3484 | 1.67 / 20.4 | element 4, asphere |
| 8 | -188.0000 | 0.5503 | air | asphere |
| 9 | 14.1596 | 0.675 | 1.55 / 56.1 | element 5, asphere |
| 10 | -3.9391 | 0.9544 | air | asphere |
| 11 | -4.7298 | 0.4949 | 1.54 / 55.9 | element 6, asphere |
| 12 | 3.1634 | 0.4673 | air | asphere |
| 13 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 14 | infinity | 0.1348 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -2.4615 | 3.6681E-02 | 5.93E-04 | -3.67E-03 | 7.25E-03 | -7.35E-03 | 4.808E-03 | -2.03E-03 | 5.04E-04 | -5.9E-05 |
| 2 | -5.3507 | -4.715E-02 | 6.4183E-02 | -5.507E-02 | 2.7683E-02 | 1.438E-03 | -1.354E-02 | 9.302E-03 | -2.79E-03 | 3.17E-04 |
| 3 | -18.5105 | -4.392E-02 | 6.0817E-02 | -4.435E-02 | 1.3858E-02 | 1.7006E-02 | -2.593E-02 | 1.5887E-02 | -4.77E-03 | 5.72E-04 |
| 4 | -6.143 | 6.21E-03 | 1.6447E-02 | -5.5E-03 | -2.809E-02 | 1.1017E-01 | -1.8106E-01 | 1.6253E-01 | -7.681E-02 | 1.5189E-02 |
| 5 | -77.8887 | -4.252E-02 | -4.22E-02 | 1.6E-01 | -4.8055E-01 | 8.7286E-01 | -9.9231E-01 | 6.8634E-01 | -2.6432E-01 | 4.3711E-02 |
| 6 | -42.1714 | -8.621E-02 | 3.3396E-02 | -2.892E-02 | 1.2038E-02 | 3.65E-03 | -2.091E-02 | 2.1199E-02 | -8.96E-03 | 1.443E-03 |
| 7 | -99 | -1.3032E-01 | 7.0386E-02 | -4.767E-02 | 5.6543E-02 | -6.542E-02 | 4.0926E-02 | -1.377E-02 | 2.66E-03 | -2.7E-04 |
| 8 | -99 | -1.0209E-01 | 4.397E-02 | -1.862E-02 | 1.7965E-02 | -1.902E-02 | 1.1227E-02 | -3.71E-03 | 6.93E-04 | -5.8E-05 |
| 9 | -96.7271 | -2.457E-02 | -2.054E-02 | 1.7926E-02 | -1.318E-02 | 7.76E-03 | -3.09E-03 | 7.3E-04 | -9.1E-05 | 4.51E-06 |
| 10 | -4.2342 | -3.1E-04 | -1.833E-02 | 8.784E-03 | -3.1E-03 | 1.132E-03 | -2.9E-04 | 4.19E-05 | -3.1E-06 | 9.24E-08 |
| 11 | 0.0196 | -8.151E-02 | 2.4938E-02 | -2.43E-03 | -3.1E-05 | 2.26E-05 | -1.1E-06 | -4.9E-08 | 6.02E-09 | -1.5E-10 |
| 12 | -15.4098 | -4.388E-02 | 1.2668E-02 | -2.69E-03 | 4.58E-04 | -6.2E-05 | 6.07E-06 | -3.8E-07 | 1.35E-08 | -2E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.38 | mm | 0.0868 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.535 for 1.54 / 55.9,
  1.546 for 1.55 / 56.1, 1.667 for 1.67 / 20.4, 1.678 for 1.68 / 19.2 the focal length is 5.378 mm
  and the rays meet; with the printed ones it is 5.302 mm. These finer indices are those of common
  plastics and glasses with the same Abbe number, our choice.
- The patent does not print the F-number and the field directly. They follow from two conditions of
  its Table 19: TTL f / (ImgH EPD) = 2.56 and f tan(half field) = 4.44 mm. The image height is 4.55
  mm.
