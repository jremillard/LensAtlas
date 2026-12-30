# Miniature camera lens, 6 elements, 4.229 mm, f/2.2

- lens: US10473893B2/table-9
- source: US10473893B2
- example: Table 9, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.229
- f_number: 2.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.229 mm at f/2.2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.2 behind surface 1, as printed in the patent.
- F-number 2.2 (focal length divided by entrance pupil diameter).
- Field: image heights up to 3.928.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.914 | 0.424 | 1.5439 / 55.95 | element 1, asphere |
| 2 | 5.216 | 0.05 | air | asphere |
| 3 | 4.548 | 0.184 | 1.6448 / 22.44 | element 2, asphere |
| 4 | 2.851 | 0.468 | air | asphere |
| 5 | 20.055 | 0.549 | 1.7130 / 53.87 | element 3, asphere |
| 6 | -4.495 | 0.309 | air | asphere |
| 7 | -4.509 | 0.306 | 2.1021 / 16.77 | element 4, asphere |
| 8 | -6.924 | 0.425 | air | asphere |
| 9 | 2.954 | 0.448 | 1.5352 / 56.12 | element 5, asphere |
| 10 | 18.185 | 1.011 | air | asphere |
| 11 | -1.464 | 0.276 | 1.5352 / 56.12 | element 6, asphere |
| 12 | -18.701 | 0.35 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 | filter or cover glass |
| 14 | infinity | 0.14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.69553 | -2.0036E-03 | -2.702E-03 | -3.8703E-02 | -8.0858E-03 | 8.5363E-03 | 3.0432E-02 | -2.8171E-02 |
| 2 | 2.2882 | -1.3674E-01 | 1.0406E-01 | -3.6899E-02 | -3.4232E-02 | 1.4207E-02 | 9.3084E-03 | -1.4604E-02 |
| 3 | 13.834 | -1.4765E-01 | 1.8984E-01 | -5.2064E-02 | -2.6204E-02 | 5.6017E-03 | 9.168E-03 | -1.7712E-02 |
| 4 | 5.3283 | -4.7318E-02 | 8.6933E-02 | -3.803E-02 | 1.2406E-02 | -2.8363E-02 | 4.0826E-02 | -3.4646E-02 |
| 5 | 0 | -5.4382E-02 | -1.3767E-02 | -1.9524E-02 | -2.0635E-02 | 3.0278E-02 | -1.9124E-02 | 8.9491E-03 |
| 6 | -3.896 | -6.8793E-02 | -3.4015E-02 | 6.4911E-03 | 5.0744E-03 | -1.3474E-02 | 8.5181E-03 | -2.1544E-03 |
| 7 | -54.749 | -1.314E-01 | 7.705E-02 | -1.1058E-02 | -7.6792E-04 | 1.8212E-03 | -1.3697E-03 | 2.6591E-04 |
| 8 | -69.877 | -1.0901E-01 | 5.7258E-02 | -3.5726E-03 | -2.2648E-03 | -7.5426E-05 | 1.8445E-04 | -2.6605E-05 |
| 9 | -2.3614 | -6.5083E-02 | 6.5637E-05 | -1.0409E-03 | -1.3672E-03 | 6.4104E-04 | -1.6491E-04 | 1.0379E-06 |
| 10 | 0 | 2.7583E-02 | -3.1373E-02 | 8.9768E-03 | -1.5674E-03 | 1.7588E-04 | -1.5385E-05 | 1.1125E-06 |
| 11 | -1.2931 | 2.0024E-02 | -1.5381E-02 | 5.9418E-03 | -9.7402E-04 | 9.1513E-05 | -4.2222E-06 | -2.6856E-08 |
| 12 | -23.31 | 5.1495E-03 | -8.311E-03 | 2.6935E-03 | -5.0598E-04 | 5.3001E-05 | -2.6849E-06 | 5.0672E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.229 | mm | 0.0169 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  7, 8, 9, 10, 11, 12, 15, 16.
