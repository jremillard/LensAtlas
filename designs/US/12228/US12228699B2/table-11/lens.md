# Telephoto lens, 7 elements, 30.9 mm, f/4.64

- lens: US12228699B2/table-11
- source: US12228699B2
- example: Table 11, TABLE-US-00011 in text.md
- type: telephoto lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 30.9
- f_number: 4.64
- half_field_deg: 5.935
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system". It
has 7 elements and 9 aspheric surfaces. The focal length is 30.9 mm at f/4.64, with a half field of
5.935 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number 4.64 (focal length divided by entrance pupil diameter).
- Half field: 5.935 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 5.5 | 1.723 / 29.5 | element 1 |
| 2 | infinity | 5.5 | 1.723 / 29.5 | element 2 |
| 3 | infinity | 3 | air |  |
| 4 | 5.83 | 1.993 | 1.534 / 55.7 | element 3, asphere |
| 5 | -70.76 | 0.035 | air | asphere |
| 6 | 249.32 | 1.106 | 1.646 / 23.5 | element 4, asphere |
| 7 | 4.97 | 0.948 | air | asphere |
| 8 | 5.36 | 1.599 | 1.668 / 20.4 | element 5, asphere |
| 9 | -39.09 | 0.074 | air | asphere |
| 10 | -100.72 | 0.682 | 1.641 / 23.9 | element 6 |
| 11 | 5.74 | 1.561 | air | asphere |
| 12 | 15.82 | 1 | 1.546 / 56.1 | element 7, asphere |
| 13 | 16.96 | 15.391 | air | asphere |
| 14 | infinity | 0.11 | 1.519 / 64.2 | filter or cover glass |
| 15 | infinity | 2.499 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 4 | -0.44733 | 1.5397E-04 | 5.3814E-06 | 1.3136E-07 | 9.4562E-10 | 8.3128E-11 | 2.1504E-11 | 2.2129E-12 | -7.0435E-14 | -8.0225E-14 |
| 5 | -7.8389 | 1.0797E-04 | 1.5024E-07 | 2.8275E-07 | 2.7428E-08 | 1.4676E-09 | 5.305E-11 | -6.2149E-12 | -1.1921E-12 | 1.0117E-13 |
| 6 | 99 | -1.9296E-04 | 1.1757E-05 | 1.8509E-07 | 1.1105E-08 | 1.2581E-09 | 1.3962E-10 | 1.5276E-11 | 9.7723E-13 | 1.0704E-14 |
| 7 | 0.15108 | -5.402E-04 | -2.9744E-06 | -5.7508E-07 | 3.4314E-08 | 5.2191E-09 | 4.6523E-10 | 4.2533E-12 | -4.5167E-12 | -3.8053E-13 |
| 8 | 0.37211 | -4.0178E-04 | 1.3631E-05 | -3.3591E-07 | -9.0677E-08 | -7.5636E-09 | -6.0163E-10 | 2.2294E-11 | 5.8538E-12 | -1.3481E-13 |
| 9 | -62.207 | 8.7551E-06 | 6.8135E-05 | -1.7282E-06 | -4.6886E-07 | 1.5444E-08 | 1.2137E-08 | -1.5052E-09 | 1.6873E-10 | -5.4027E-12 |
| 11 | 0.42974 | -5.9912E-04 | 1.5161E-05 | -3.5285E-06 | -7.2565E-07 | -2.0232E-07 | -4.7674E-08 | 6.1783E-10 | 3.0882E-10 | 1.245E-12 |
| 12 | -7.3973 | -1.5743E-03 | -2.4746E-05 | -9.7312E-06 | -3.2992E-06 | -3.9745E-07 | 3.9234E-08 | -6.7656E-11 | -2.79E-11 | -1.6919E-12 |
| 13 | -24.785 | -4.4688E-04 | -6.6957E-05 | -2.1472E-05 | 3.3558E-06 | -7.0986E-07 | 6.0399E-08 | -7.3599E-11 | -9.2151E-12 | -2.6592E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 30.9 | mm | 0.214 | printed | TABLE-US-00011 or the text next to it |
| ih | image height of the chief ray, magnitude | 5.935 deg | 3.201 | mm | 0.064 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
