# Camera lens, 7 elements, 8.747 mm, f/1.43

- lens: US12449640B2/table-1
- source: US12449640B2
- example: Table 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.747
- f_number: 1.43
- half_field_deg: 30.35
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It has 7
elements and 4 aspheric surfaces. The focal length is 8.747 mm at f/1.43, with a half field of 30.35
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number 1.43 (focal length divided by entrance pupil diameter).
- Half field: 30.35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -21.21013 | 1 | 1.5168 / 64.20 | element 1 |
| 2 | 9.21712 | 4.214 | air |  |
| 3 | 1334.20589 | 1.797 | 1.8062 / 40.91 | element 2, asphere |
| 4 | -13.93507 | 1.441 | air | asphere |
| 5 | infinity | 4.044 | air | stop |
| 6 | 36.31558 | 3.898 | 1.4970 / 81.55 | element 3 |
| 7 | -7.51041 | 0.75 | 1.7888 / 28.43 | element 4 |
| 8 | -9.83729 | 0.1 | air |  |
| 9 | 94.31370 | 0.75 | 1.7888 / 28.43 | element 5 |
| 10 | 8.49507 | 3.547 | 1.8160 / 46.62 | element 6 |
| 11 | -25.81637 | 0.155 | air |  |
| 12 | 9.18881 | 2.497 | 1.6930 / 52.93 | element 7, asphere |
| 13 | 5.46502 | 2.707 | air | asphere |
| 14 | infinity | 0.4 | 1.5168 / 64.20 | filter or cover glass |
| 15 | infinity | 3.191 | air |  |
| 16 | infinity | 0.5 | 1.5168 / 64.20 | filter or cover glass |
| 17 | infinity | 0.55 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -0.53113605 | -4.2107345E-04 | -6.9731615E-06 | 1.1549888E-07 | 2.0080863E-09 | -3.6623246E-11 | 0 | 0 |
| 4 | 0 | -2.3102037E-04 | -6.416034E-06 | 1.7943526E-07 | -1.6392336E-09 | 3.6189266E-12 | -1.4070865E-13 | 0 |
| 12 | -0.012427523 | -4.9831571E-04 | -6.7817037E-08 | -1.1911453E-06 | 5.0151701E-08 | -8.0812494E-10 | -4.3578279E-13 | -2.2631205E-15 |
| 13 | -0.0065785585 | -6.0498027E-04 | -3.4634122E-05 | -2.0940365E-07 | -1.2417232E-08 | -1.001868E-10 | -6.1758119E-12 | -7.2364914E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.747 | mm | 0.035 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 30.35 deg | 4.626 | mm | 0.0925 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, none,
  5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16.
