# Miniature camera lens, 6 elements, 1.18 mm, f/2.1

- lens: US10901185B2/table-19
- source: US10901185B2
- example: Table 19, TABLE-US-00019 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.18
- f_number: 2.1
- half_field_deg: 90
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Optical imaging
system". It has 6 elements and 10 aspheric surfaces. The focal length is 1.18 mm at f/2.1, with a
half field of 90 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number 2.1 (focal length divided by entrance pupil diameter).
- Half field: 90 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.5914 | 0.45 | 1.59 / 58.3 | element 1 |
| 2 | 0.9008 | 0.7104 | air |  |
| 3 | -8.6156 | 1 | 1.67 / 20.4 | element 2, asphere |
| 4 | -4.1145 | 0.0513 | air | asphere |
| 5 | infinity | 0.115 | air | stop |
| 6 | 1.2006 | 0.5829 | 1.55 / 56.1 | element 3, asphere |
| 7 | -0.9736 | 0.03 | air | asphere |
| 8 | -2.3089 | 0.22 | 1.65 / 23.5 | element 4, asphere |
| 9 | 1.1434 | 0.0843 | air | asphere |
| 10 | 1.7557 | 0.5047 | 1.55 / 56.1 | element 5, asphere |
| 11 | -5.0624 | 0.4021 | air | asphere |
| 12 | 0.9254 | 0.3403 | 1.54 / 55.9 | element 6, asphere |
| 13 | 0.8792 | 0.5553 | air | asphere |
| 14 | infinity | 0.11 | 1.52 / 64.2 | filter or cover glass |
| 15 | infinity | 0.2851 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | -81.6476 | -1.5441E-01 | 2.8496E-01 | -2.722E+00 | 1.5158E+01 | -5.2058E+01 | 1.1227E+02 | -1.4721E+02 | 1.072E+02 | -3.3189E+01 |
| 4 | -1.0055 | -3.1313E-01 | -1.1324E+00 | 4.5353E+01 | -5.9206E+02 | 4.5819E+03 | -2.1927E+04 | 6.3593E+04 | -1.0241E+05 | 7.0311E+04 |
| 6 | -2.0988 | -3.0194E-01 | 9.7125E-01 | -4.5104E+00 | 3.0534E+01 | -1.6842E+02 | 6.1467E+02 | -1.3648E+03 | 1.6726E+03 | -8.5142E+02 |
| 7 | -1.5588 | 1.0562E+00 | -2.0817E+01 | 1.9571E+02 | -1.1615E+03 | 4.5977E+03 | -1.2127E+04 | 2.0489E+04 | -2.0071E+04 | 8.6953E+03 |
| 8 | 4.5562 | 8.3253E-01 | -2.031E+01 | 1.8564E+02 | -1.0265E+03 | 3.7583E+03 | -9.1879E+03 | 1.4446E+04 | -1.3225E+04 | 5.3751E+03 |
| 9 | -3.161 | -3.9452E-01 | 2.1001E-01 | 4.7414E+00 | -8.9018E+00 | -5.3153E+01 | 3.0177E+02 | -6.5469E+02 | 6.8427E+02 | -2.8518E+02 |
| 10 | -8.0801 | -6.7929E-01 | 4.4959E+00 | -2.7563E+01 | 1.3601E+02 | -4.6128E+02 | 1.0322E+03 | -1.4427E+03 | 1.1334E+03 | -3.8122E+02 |
| 11 | 31.9201 | -7.6844E-01 | 2.2218E+00 | -3.5255E+00 | -5.0936E+00 | 5.2811E+01 | -1.5093E+02 | 2.2453E+02 | -1.7196E+02 | 5.306E+01 |
| 12 | -5.1927 | -2.4723E-01 | -5.3968E-01 | 1.9358E+00 | -2.6476E+00 | 1.5893E+00 | 3.8603E-01 | -1.3256E+00 | 8.5576E-01 | -1.9836E-01 |
| 13 | -1.0646 | -5.9527E-01 | 7.8865E-02 | 1.3707E+00 | -3.2811E+00 | 4.2361E+00 | -3.4033E+00 | 1.6824E+00 | -4.6663E-01 | 5.5295E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.18 | mm | 0.0151 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.544 for 1.54 / 55.9,
  1.546 for 1.55 / 56.1, 1.646 for 1.65 / 23.5, 1.667 for 1.67 / 20.4 the focal length is 1.183 mm
  and the rays meet; with the printed ones it is 1.17 mm. These finer indices are those of common
  plastics and glasses with the same Abbe number, our choice.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, none,
  5, 6, 7, 8, 9, 10, 11, 12, 13, 14.
