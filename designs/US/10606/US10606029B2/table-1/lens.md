# Miniature camera lens, 6 elements, 4.122 mm, f/2.2

- lens: US10606029B2/table-1
- source: US10606029B2
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.122
- f_number: 2.2
- half_field_deg: 43.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.122 mm at f/2.2, with a half field of
43.1 degrees.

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
- Half field: 43.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.838 | 0.43 | 1.5439 / 55.95 | element 1, asphere |
| 2 | 5.609 | 0.088 | air | asphere |
| 3 | 5.733 | 0.404 | 1.6448 / 22.44 | element 2, asphere |
| 4 | 3.051 | 0.307 | air | asphere |
| 5 | 8.773 | 0.604 | 1.5439 / 55.95 | element 3, asphere |
| 6 | -5.345 | 0.267 | air | asphere |
| 7 | -4.301 | 0.362 | 1.7174 / 29.52 | element 4, asphere |
| 8 | -15.103 | 0.257 | air | asphere |
| 9 | 3.061 | 0.56 | 1.7130 / 53.87 | element 5, asphere |
| 10 | -46.883 | 0.853 | air | asphere |
| 11 | -1.337 | 0.231 | 1.5352 / 56.12 | element 6, asphere |
| 12 | -15.741 | 0.35 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 | filter or cover glass |
| 14 | infinity | 0.183 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.44744 | 3.0863E-03 | -1.3888E-02 | -1.9237E-02 | 9.3463E-03 | 2.3034E-03 | 1.0576E-02 | -2.2049E-02 |
| 2 | -2.3147 | -1.4443E-01 | 9.3713E-02 | -2.1871E-02 | -1.9982E-02 | 1.2521E-02 | -1.8606E-03 | -1.6208E-02 |
| 3 | 12.302 | -1.6915E-01 | 1.771E-01 | -5.6734E-02 | -1.811E-02 | 1.4167E-02 | 1.0395E-02 | -1.7432E-02 |
| 4 | 4.6534 | -5.411E-02 | 7.4981E-02 | -2.7772E-02 | 1.7784E-02 | -3.0352E-02 | 4.3617E-02 | -2.7198E-02 |
| 5 | 0 | -5.7951E-02 | 2.4435E-03 | -1.5846E-02 | -1.9345E-02 | 2.8662E-02 | -2.2936E-02 | 1.1983E-02 |
| 6 | -0.34478 | -6.775E-02 | -2.6242E-02 | 1.8552E-03 | 3.242E-03 | -1.3559E-02 | 8.7974E-03 | -1.8882E-03 |
| 7 | -44.727 | -1.2234E-01 | 7.1539E-02 | -1.3878E-02 | -1.3572E-04 | 2.4919E-03 | -1.2829E-03 | 1.5615E-04 |
| 8 | 16.269 | -1.2366E-01 | 6.0219E-02 | -9.7713E-04 | -2.1187E-03 | -3.2703E-04 | 1.118E-04 | -8.9313E-08 |
| 9 | -2.8858 | -5.9055E-02 | 2.369E-03 | -6.7706E-04 | -1.1081E-03 | 5.8046E-04 | -1.8464E-04 | 2.4932E-05 |
| 10 | 0 | 3.9518E-02 | -3.2236E-02 | 8.9722E-03 | -1.5516E-03 | 1.7853E-04 | -1.5658E-05 | 9.1118E-07 |
| 11 | -1.6372 | 2.2764E-02 | -1.5538E-02 | 5.8393E-03 | -9.872E-04 | 8.9929E-05 | -4.2344E-06 | 6.9361E-08 |
| 12 | -165.92 | 6.4718E-03 | -8.2377E-03 | 2.6601E-03 | -5.1104E-04 | 5.2722E-05 | -2.6676E-06 | 5.727E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.122 | mm | 0.0165 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 43.1 deg | 3.928 | mm | 0.0786 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  7, 8, 9, 10, 11, 12, 15, 16.
