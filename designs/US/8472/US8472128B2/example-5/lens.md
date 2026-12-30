# Miniature camera lens, 6 elements, 3.02 mm, f/2.6

- lens: US8472128B2/example-5
- source: US8472128B2
- example: Example 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.02
- f_number: 2.6
- half_field_deg: 36.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 3.02 mm at f/2.6, with a
half field of 36.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 2.6 (focal length divided by entrance pupil diameter).
- Half field: 36.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.039 | air | stop |
| 2 | 6.862500 | 0.574 | 1.514 / 56.8 | element 1, asphere |
| 3 | -1.319710 | 0.1 | air | asphere |
| 4 | 4.309700 | 0.265 | 1.650 / 21.4 | element 2, asphere |
| 5 | 1.520150 | 0.335 | air | asphere |
| 6 | -6.376100 | 0.316 | 1.583 / 30.2 | element 3, asphere |
| 7 | 11.882200 | 0.174 | air | asphere |
| 8 | 7.428500 | 0.664 | 1.544 / 55.9 | element 4, asphere |
| 9 | -2.516550 | 0.12 | air | asphere |
| 10 | -5.697100 | 0.373 | 1.530 / 55.8 | element 5, asphere |
| 11 | -0.879000 | 0.1 | air | asphere |
| 12 | 3.198500 | 0.28 | 1.544 / 55.9 | element 6, asphere |
| 13 | 0.575330 | 0.7 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 | filter or cover glass |
| 15 | infinity | 0.191 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -20 | -1.59425E-01 | -2.14119E-01 | 6.66167E-02 | -5.86568E-01 | 8.6464E-02 | -8.68706E-02 |
| 3 | -4.57116 | -2.42321E-01 | -8.949E-02 | 3.38885E-02 | -1.233E-01 | 7.96735E-02 | -2.04201E-01 |
| 4 | -20 | -8.59161E-02 | -9.10599E-02 | 4.00208E-01 | -8.24052E-01 | 9.50218E-01 | -4.25936E-01 |
| 5 | -6.87985 | 1.44314E-02 | -7.40514E-02 | 1.81699E-01 | -3.38506E-01 | 3.22213E-01 | -1.27422E-01 |
| 6 | -15.3094 | -9.98192E-02 | 5.54182E-02 | 3.24501E-01 | -2.9402E-01 | 7.77454E-02 | 0 |
| 7 | -20 | -1.51147E-01 | -3.67312E-02 | 1.19753E-01 | -5.37421E-02 | 4.00632E-02 | 0 |
| 8 | -13.712 | 4.36029E-02 | -4.61614E-02 | -1.6843E-01 | 2.79571E-01 | -1.90913E-01 | 4.97017E-02 |
| 9 | 0.0861598 | 4.36213E-02 | -3.50616E-02 | 9.2395E-03 | 5.59138E-03 | -4.45314E-03 | 0 |
| 10 | 3 | 1.07644E-02 | -1.41504E-02 | -9.93786E-03 | 7.58629E-04 | 7.93272E-04 | 0 |
| 11 | -7.91197 | 7.20492E-02 | 7.85192E-02 | -1.29113E-01 | 6.4716E-02 | -1.70894E-02 | 2.31976E-03 |
| 12 | -1 | -1.36287E-01 | 2.80232E-02 | 8.37914E-03 | -5.58327E-03 | -3.72498E-04 | 3.46478E-04 |
| 13 | -4.029 | -1.027E-01 | 4.1298E-02 | -1.19706E-02 | 1.76996E-03 | -1.43329E-04 | 3.81563E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.02 | mm | 0.0121 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
