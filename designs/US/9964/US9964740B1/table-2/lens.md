# Miniature camera lens, 5 elements, 5.364 mm

- lens: US9964740B1/table-2
- source: US9964740B1
- example: Table 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.364
- half_field_deg: 25.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC TECHNOLOGIES PTE. LTD. from the patent "Optical camera lens". It has
5 elements and 10 aspheric surfaces. The focal length is 5.364 mm, with a half field of 25.9
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.462 behind surface 1, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 25.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.56100 | 0.892 | 1.5441 / 56.12 | element 1, asphere |
| 2 | -77.83669 | 0.11 | air | asphere |
| 3 | -14.42518 | 0.27 | 1.6614 / 20.41 | element 2, asphere |
| 4 | 3.61712 | 0.572 | air | asphere |
| 5 | 17.33969 | 0.265 | 1.6614 / 20.41 | element 3, asphere |
| 6 | -13.89618 | 0.591 | air | asphere |
| 7 | -4.18096 | 0.25 | 1.5441 / 56.12 | element 4, asphere |
| 8 | -7.67913 | 1.113 | air | asphere |
| 9 | -2.63320 | 0.336 | 1.5441 / 56.12 | element 5, asphere |
| 10 | -10.10826 | 0.2 | air | asphere |
| 11 | infinity | 0.21 | 1.5168 / 64.17 | filter or cover glass |
| 12 | infinity | 0.29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.028031 | -6.5368E-03 | 1.0589E-02 | -1.6376E-02 | 1.0918E-02 | -1.6855E-03 | -9.0514E-04 | 3.4812E-04 |
| 2 | 300 | 1.2117E-02 | -6.6422E-04 | 1.9159E-02 | -1.1185E-02 | -1.5835E-04 | -2.4142E-04 | -1.4983E-05 |
| 3 | 47.091 | 2.9976E-02 | 1.0301E-02 | 5.6585E-03 | -3.3961E-03 | -4.8888E-03 | -4.7476E-03 | 3.1877E-03 |
| 4 | 10.13 | 2.0273E-02 | 2.1928E-02 | 1.4248E-02 | -2.2937E-02 | 3.9406E-04 | 1.8496E-02 | -8.0593E-03 |
| 5 | -299.8 | -2.5153E-03 | 1.2178E-02 | 2.7506E-02 | 8.8292E-03 | 1.9058E-03 | 4.9803E-04 | 9.3173E-03 |
| 6 | -236.49 | -3.5951E-02 | 1.4495E-02 | -1.6603E-03 | 2.8727E-02 | 6.7832E-05 | -4.3498E-02 | 5.0609E-02 |
| 7 | 5.7421 | -1.2621E-01 | -2.8686E-02 | -2.9046E-02 | -1.4172E-02 | -2.2905E-03 | -1.9958E-02 | 9.6325E-03 |
| 8 | 28.987 | -6.4465E-02 | 7.7653E-03 | -1.3952E-02 | 3.8401E-03 | 1.6749E-03 | 8.6871E-04 | -2.2939E-04 |
| 9 | -0.12051 | -6.8791E-03 | 6.951E-03 | -1.5206E-04 | -1.8825E-04 | 3.9015E-05 | 1.3562E-05 | -3.0129E-06 |
| 10 | 11.533 | -2.8783E-02 | 2.4127E-03 | -8.3612E-04 | 2.0886E-04 | -1.1159E-05 | -4.6314E-06 | 9.842E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.364 | mm | 0.0215 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
