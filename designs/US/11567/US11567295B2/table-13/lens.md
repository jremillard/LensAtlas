# Wide-angle lens, 7 elements, 2.37 mm, f/2.4

- lens: US11567295B2/table-13
- source: US11567295B2
- example: Table 13, TABLE-US-00013 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.37
- f_number: 2.4
- half_field_deg: 67.6
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging lens
assembly". It has 7 elements and 10 aspheric surfaces. The focal length is 2.37 mm at f/2.4, with a
half field of 67.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number 2.4 (focal length divided by entrance pupil diameter).
- Half field: 67.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.6411 | 1 | 1.77 / 49.60 | element 1 |
| 2 | 2.2335 | 1.6565 | air |  |
| 3 | 19.1567 | 0.37 | 1.54 / 56.10 | element 2, asphere |
| 4 | 9.8609 | 0.3703 | air | asphere |
| 5 | 28.4417 | 2.1697 | 1.80 / 46.60 | element 3 |
| 6 | -3.5124 | 0.03 | air |  |
| 7 | infinity | 0.0851 | air | stop |
| 8 | 5.4977 | 1.3555 | 1.54 / 56.10 | element 4, asphere |
| 9 | -1.8793 | 0.035 | air | asphere |
| 10 | -8.1510 | 0.3842 | 1.66 / 20.40 | element 5, asphere |
| 11 | 2.7122 | 0.3052 | air | asphere |
| 12 | 6.9782 | 0.6408 | 1.54 / 56.10 | element 6, asphere |
| 13 | -51.5951 | 1.1361 | air | asphere |
| 14 | 5.8745 | 0.4856 | 1.54 / 55.70 | element 7, asphere |
| 15 | 2.6651 | 0.1827 | air | asphere |
| 16 | infinity | 0.21 | 1.52 / 64.20 | filter or cover glass |
| 17 | infinity | 0.5422 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 3 | -3.816 | 1.7099E-02 | -1.2596E-03 | 6.7157E-04 | -1.7083E-03 | 7.3207E-04 | -1.3196E-04 | 8.9166E-06 | 0 |
| 4 | 15.2006 | 4.2552E-02 | -1.5587E-03 | 9.5554E-03 | -9.7902E-03 | 5.1169E-03 | -1.2551E-03 | 1.0047E-04 | 0 |
| 8 | 9.9422 | -1.3347E-02 | -3.0059E-02 | 8.9005E-02 | -1.9948E-01 | 2.3261E-01 | -1.4486E-01 | 3.6013E-02 | 0 |
| 9 | -4.9912 | -9.2811E-02 | 5.4039E-02 | -4.1365E-02 | 3.0106E-03 | 1.4794E-02 | -9.3306E-03 | 1.6875E-03 | 0 |
| 10 | -75.3275 | -8.1982E-02 | 6.2652E-02 | -6.2777E-02 | 2.6428E-02 | 7.4994E-04 | -3.6577E-03 | 7.9317E-04 | 0 |
| 11 | -8.8842 | 9.848E-04 | 2.969E-02 | -3.5001E-02 | 2.1789E-02 | -8.0323E-03 | 1.7231E-03 | -1.656E-04 | 0 |
| 12 | -0.2246 | -4.3945E-02 | 4.2248E-02 | -3.5018E-02 | 2.5457E-02 | -1.139E-02 | 2.7142E-03 | -2.7346E-04 | 0 |
| 13 | 99.99 | -4.6774E-02 | 1.9127E-02 | -3.3715E-03 | -2.4504E-03 | 2.76E-03 | -8.3285E-04 | 7.8995E-05 | 0 |
| 14 | -94.2261 | -4.9648E-02 | -2.9445E-02 | 2.6524E-02 | -1.0861E-02 | 2.4328E-03 | -2.725E-04 | 1.1903E-05 | 0 |
| 15 | -4.5822 | -5.733E-02 | 1.052E-02 | -2.188E-04 | -4.493E+00 | 8E-04 | 1.0018E-04 | -9.2552E-06 | 3.3049E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.37 | mm | 0.0536 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.20, 1.535 for 1.54 /
  55.70, 1.544 for 1.54 / 56.10 the focal length is 2.377 mm and the rays meet; with the printed
  ones it is 2.416 mm. These finer indices are those of common plastics and glasses with the same
  Abbe number, our choice.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  none, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16.
