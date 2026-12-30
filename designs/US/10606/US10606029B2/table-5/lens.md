# Miniature camera lens, 6 elements, 4.212 mm, f/2.2

- lens: US10606029B2/table-5
- source: US10606029B2
- example: Table 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.212
- f_number: 2.2
- half_field_deg: 42.695
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.212 mm at f/2.2, with a half field of
42.695 degrees.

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
- Half field: 42.695 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.838 | 0.436 | 1.5439 / 55.95 | element 1, asphere |
| 2 | 5.328 | 0.048 | air | asphere |
| 3 | 4.595 | 0.242 | 1.6448 / 22.44 | element 2, asphere |
| 4 | 2.735 | 0.407 | air | asphere |
| 5 | 8.525 | 0.65 | 1.5439 / 55.95 | element 3, asphere |
| 6 | -4.964 | 0.298 | air | asphere |
| 7 | -4.360 | 0.363 | 1.9020 / 25.10 | element 4, asphere |
| 8 | -14.344 | 0.255 | air | asphere |
| 9 | 2.819 | 0.571 | 1.7130 / 53.87 | element 5, asphere |
| 10 | 62.669 | 0.947 | air | asphere |
| 11 | -1.446 | 0.245 | 1.5352 / 56.12 | element 6, asphere |
| 12 | -28.626 | 0.35 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 | filter or cover glass |
| 14 | infinity | 0.179 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.53519 | 1.3261E-03 | -4.215E-03 | -3.5971E-02 | -3.9814E-03 | 9.9057E-03 | 2.6469E-02 | -3.128E-02 |
| 2 | -3.266 | -1.4255E-01 | 1.1159E-01 | -3.0213E-02 | -3.5671E-02 | 1.1884E-02 | 1.1772E-02 | -2.0859E-02 |
| 3 | 14.567 | -1.5685E-01 | 1.8044E-01 | -4.8449E-02 | -1.6051E-02 | 7.2392E-03 | 2.918E-04 | -1.5631E-02 |
| 4 | 4.7827 | -4.4878E-02 | 8.194E-02 | -4.398E-02 | 1.2945E-02 | -1.8852E-02 | 5.0856E-02 | -4.5502E-02 |
| 5 | 0 | -5.3108E-02 | -1.1491E-02 | -1.5283E-02 | -2.2424E-02 | 2.2573E-02 | -2.4348E-02 | 1.6335E-02 |
| 6 | -3.0273 | -7.0742E-02 | -3.322E-02 | 1.4897E-03 | 5.0077E-03 | -1.2923E-02 | 8.3446E-03 | -2.3617E-03 |
| 7 | -51.939 | -1.2791E-01 | 7.328E-02 | -1.2515E-02 | -1.9589E-04 | 2.2211E-03 | -1.3567E-03 | 2.1413E-04 |
| 8 | -35.39 | -1.2126E-01 | 5.9129E-02 | -1.8269E-03 | -2.1811E-03 | -2.5148E-04 | 1.3732E-04 | -8.7197E-06 |
| 9 | -6.1937 | -4.9371E-02 | 4.4388E-03 | -1.8838E-03 | -1.1259E-03 | 6.9328E-04 | -1.6737E-04 | 9.6953E-06 |
| 10 | 0 | 3.9931E-02 | -3.1939E-02 | 8.9472E-03 | -1.5655E-03 | 1.7646E-04 | -1.5666E-05 | 9.7135E-07 |
| 11 | -1.3592 | 2.1757E-02 | -1.5303E-02 | 5.8793E-03 | -9.8359E-04 | 9.0196E-05 | -4.2602E-06 | 4.3693E-08 |
| 12 | -181.93 | 4.7514E-03 | -8.1777E-03 | 2.6976E-03 | -5.0747E-04 | 5.2832E-05 | -2.6913E-06 | 5.1617E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.212 | mm | 0.0168 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 42.695 deg | 3.928 | mm | 0.0786 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  7, 8, 9, 10, 11, 12, 15, 16.
