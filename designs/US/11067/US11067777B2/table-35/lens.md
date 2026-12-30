# Miniature camera lens, 7 elements, 1.72 mm, f/1.85

- lens: US11067777B2/table-35
- source: US11067777B2
- example: Table 35, TABLE-US-00035 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.72
- f_number: 1.85
- half_field_deg: 86.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging system".
It has 7 elements and 14 aspheric surfaces. The focal length is 1.72 mm at f/1.85, with a half field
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
- F-number 1.85 (focal length divided by entrance pupil diameter).
- Half field: 86.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.3155 | 0.23 | 1.54 / 55.7 | element 1, asphere |
| 2 | 1.3964 | 2.4864 | air | asphere |
| 3 | 3.7278 | 0.4298 | 1.55 / 64.1 | element 2, asphere |
| 4 | -13.6129 | 0.2156 | air | asphere |
| 5 | -9.6748 | 0.2372 | 1.67 / 20.4 | element 3, asphere |
| 6 | 556.9517 | 0.0507 | air | asphere |
| 7 | infinity | 0.03 | air | stop |
| 8 | 2.0327 | 0.6813 | 1.55 / 64.1 | element 4, asphere |
| 9 | -3.2757 | 0.5925 | air | asphere |
| 10 | -2.8045 | 0.23 | 1.67 / 20.4 | element 5, asphere |
| 11 | -9.1087 | 0.0368 | air | asphere |
| 12 | 4.3099 | 0.7224 | 1.54 / 55.7 | element 6, asphere |
| 13 | -3.7302 | 0.7123 | air | asphere |
| 14 | -1.6867 | 0.23 | 1.67 / 20.4 | element 7, asphere |
| 15 | -14.0988 | 0.315 | air | asphere |
| 16 | infinity | 0 | air |  |
| 17 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 10.4844 | -5.8896E-03 | 1.323E-04 | 1.1882E-05 | -1.2394E-06 | -3.565E-08 |
| 2 | -0.3588 | 1.2699E-02 | 2.6138E-04 | 2.6185E-03 | -5.2076E-04 | 2.1724E-05 |
| 3 | -0.2424 | -5.1891E-03 | -9.0681E-03 | -1.6555E-03 | -3.031E-03 | 0 |
| 4 | 99 | -1.8042E-02 | -2.3189E-02 | -1.7803E-03 | 1.7471E-03 | 0 |
| 5 | 80.9353 | -1.7769E-02 | -3.667E-02 | -2.1403E-02 | 8.6515E-03 | 0 |
| 6 | 99 | 1.3026E-02 | -2.0266E-02 | -2.6184E-02 | 5.2012E-04 | 0 |
| 8 | 0.0744 | 9.4389E-04 | 4.3339E-03 | -6.3072E-03 | 4.3899E-03 | 0 |
| 9 | 2.8487 | -3.3076E-02 | 1.9887E-02 | 2.3747E-02 | -6.5654E-03 | 0 |
| 10 | 3.104 | -2.3377E-02 | 2.0744E-02 | 1.9506E-02 | -4.0279E-03 | 0 |
| 11 | -99 | 3.1465E-02 | 2.2399E-02 | 5.7373E-03 | 4.3603E-04 | 0 |
| 12 | 7.2271 | -2.1073E-02 | -4.4208E-03 | 1.4531E-03 | -1.9112E-05 | 0 |
| 13 | 5.0365 | -2.7336E-02 | 4.8699E-03 | -1.6695E-04 | -1.4181E-03 | 0 |
| 14 | 0.4952 | -3.3576E-02 | 4.4795E-04 | 1.0971E-03 | -5.4839E-05 | 0 |
| 15 | 52.5878 | -3.2906E-02 | 5.6333E-03 | -1.1128E-04 | -3.8457E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.72 | mm | 0.0391 | printed | TABLE-US-00035 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives 2.5 mm as image height at the edge of the field.
- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals, so the focal length that follows from the table
  (1.688 mm) can differ a little from the printed one.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  none, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16.
