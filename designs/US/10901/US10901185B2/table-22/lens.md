# Miniature camera lens, 6 elements, 1.19 mm, f/2

- lens: US10901185B2/table-22
- source: US10901185B2
- example: Table 22, TABLE-US-00022 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.19
- f_number: 2
- half_field_deg: 90
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Optical imaging
system". It has 6 elements and 10 aspheric surfaces. The focal length is 1.19 mm at f/2, with a half
field of 90 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number 2 (focal length divided by entrance pupil diameter).
- Half field: 90 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.5914 | 0.45 | 1.59 / 58.3 | element 1 |
| 2 | 0.9400 | 0.7035 | air |  |
| 3 | -8.0728 | 1 | 1.67 / 20.4 | element 2, asphere |
| 4 | -4.4553 | 0.0327 | air | asphere |
| 5 | infinity | 0.1288 | air | stop |
| 6 | 1.1651 | 0.5817 | 1.55 / 56.1 | element 3, asphere |
| 7 | -0.9832 | 0.03 | air | asphere |
| 8 | -2.3632 | 0.22 | 1.65 / 23.5 | element 4, asphere |
| 9 | 1.1347 | 0.0815 | air | asphere |
| 10 | 1.7355 | 0.5063 | 1.55 / 56.1 | element 5, asphere |
| 11 | -5.0613 | 0.3822 | air | asphere |
| 12 | 0.9257 | 0.358 | 1.54 / 55.9 | element 6, asphere |
| 13 | 0.8564 | 0.5258 | air | asphere |
| 14 | infinity | 0.1526 | 1.52 / 64.2 | filter or cover glass |
| 15 | infinity | 0.2555 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | -53.9168 | -1.5918E-01 | 2.8836E-01 | -2.7325E+00 | 1.4854E+01 | -4.9213E+01 | 1.016E+02 | -1.2677E+02 | 8.7412E+01 | -2.5524E+01 |
| 4 | 2.6285 | -3.5919E-01 | -3.4873E-01 | 3.0268E+01 | -3.9473E+02 | 2.9508E+03 | -1.349E+04 | 3.7153E+04 | -5.6584E+04 | 3.6637E+04 |
| 6 | -2.2285 | -3.1217E-01 | 9.9E-01 | -4.4514E+00 | 3.1538E+01 | -1.8405E+02 | 6.9557E+02 | -1.5708E+03 | 1.9322E+03 | -9.8005E+02 |
| 7 | -1.6176 | 1.0597E+00 | -2.0461E+01 | 1.9097E+02 | -1.1312E+03 | 4.4826E+03 | -1.1857E+04 | 2.011E+04 | -1.9786E+04 | 8.6098E+03 |
| 8 | 4.4255 | 7.9566E-01 | -1.9651E+01 | 1.7936E+02 | -9.8665E+02 | 3.5902E+03 | -8.7233E+03 | 1.3635E+04 | -1.2413E+04 | 5.0196E+03 |
| 9 | -3.1549 | -4.1116E-01 | 1.7073E-01 | 5.9658E+00 | -1.6039E+01 | -3.1252E+01 | 2.6325E+02 | -6.1933E+02 | 6.7344E+02 | -2.8823E+02 |
| 10 | -7.1341 | -6.5934E-01 | 4.3844E+00 | -2.7657E+01 | 1.4037E+02 | -4.8685E+02 | 1.108E+03 | -1.5687E+03 | 1.2454E+03 | -4.2294E+02 |
| 11 | 31.7541 | -7.7501E-01 | 2.0958E+00 | -1.8308E+00 | -1.5266E+01 | 8.7968E+01 | -2.2461E+02 | 3.1626E+02 | -2.3342E+02 | 6.9816E+01 |
| 12 | -5.603 | -2.5321E-01 | -7.4685E-01 | 2.5727E+00 | -3.7881E+00 | 2.8476E+00 | -3.3044E-01 | -1.3088E+00 | 1.0667E+00 | -2.8097E-01 |
| 13 | -1.0955 | -6.2951E-01 | 7.1374E-02 | 1.5324E+00 | -3.6715E+00 | 4.7435E+00 | -3.8026E+00 | 1.8719E+00 | -5.1646E-01 | 6.0864E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.19 | mm | 0.015 | printed | TABLE-US-00022 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.544 for 1.54 / 55.9,
  1.546 for 1.55 / 56.1, 1.646 for 1.65 / 23.5, 1.667 for 1.67 / 20.4 the focal length is 1.193 mm
  and the rays meet; with the printed ones it is 1.18 mm. These finer indices are those of common
  plastics and glasses with the same Abbe number, our choice.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, none,
  5, 6, 7, 8, 9, 10, 11, 12, 13, 14.
