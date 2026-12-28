# Miniature camera lens, 6 elements, 4.22 mm, f/2.2

- lens: US10409036B2/embodiment-1
- source: US10409036B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.22
- f_number: 2.2
- half_field_deg: 42.69
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.22 mm at f/2.2, with a half field of
42.69 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.69 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.2 | air | stop in the patent, stop |
| 2 | 1.75 | 0.481 | 1.5439 / 55.95 | 1 in the patent, element 1, asphere |
| 3 | 6.185 | 0.049 | air | 2 in the patent, asphere |
| 4 | 5.619 | 0.312 | 1.7174 / 29.52 | 3 in the patent, element 2, asphere |
| 5 | 2.777 | 0.35 | air | 4 in the patent, asphere |
| 6 | 7.579 | 0.58 | 1.5439 / 55.95 | 5 in the patent, element 3, asphere |
| 7 | -4.775 | 0.144 | air | 6 in the patent, asphere |
| 8 | -3.967 | 0.582 | 1.6355 / 23.97 | 7 in the patent, element 4, asphere |
| 9 | -19.776 | 0.33 | air | 8 in the patent, asphere |
| 10 | 2.407 | 0.665 | 1.5352 / 56.12 | 9 in the patent, element 5, asphere |
| 11 | -20.423 | 0.799 | air | 10 in the patent, asphere |
| 12 | -1.423 | 0.199 | 1.713 / 53.87 | 11 in the patent, element 6, asphere |
| 13 | -12.141 | 0.35 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.14 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.15089 | 1.0545E-02 | 7.7782E-03 | -1.7184E-04 | 8.4138E-03 | -1.0447E-02 | 5.0327E-03 | 1.8589E-04 |
| 3 | 17.611 | -1.3979E-01 | 1.2397E-01 | -1.3963E-02 | -3.199E-02 | -3.7238E-03 | -5.9692E-03 | 2.878E-03 |
| 4 | 16.316 | -1.7032E-01 | 1.6634E-01 | -5.9E-02 | -2.5574E-02 | 7.4115E-03 | 8.1457E-03 | -1.2882E-02 |
| 5 | 4.2582 | -6.446E-02 | 6.5629E-02 | -3.2105E-02 | 1.9881E-02 | -3.1761E-02 | 4.1603E-02 | -2.0516E-02 |
| 6 | 0 | -4.3135E-02 | -1.3956E-02 | -1.4915E-02 | -2.2057E-02 | 1.8936E-02 | -2.8656E-02 | 2.0505E-02 |
| 7 | 5.6699 | -7.5772E-02 | -1.6674E-02 | -5.8044E-03 | 2.3157E-05 | -1.0289E-02 | 1.1731E-02 | -4.7594E-03 |
| 8 | -31.462 | -1.3471E-01 | 7.2209E-02 | -9.4015E-03 | 1.3033E-03 | 2.2452E-03 | -1.6158E-03 | -2.766E-05 |
| 9 | -209.95 | -1.1939E-01 | 5.9065E-02 | -1.3534E-03 | -2.0879E-03 | -2.9442E-04 | 1.1496E-04 | -3.2636E-06 |
| 10 | -3.1512 | -6.0881E-02 | 5.1338E-03 | -9.9739E-04 | -1.0225E-03 | 6.1227E-04 | -1.8627E-04 | 2.1444E-05 |
| 11 | -402.31 | 3.9466E-02 | -3.1727E-02 | 8.9906E-03 | -1.554E-03 | 1.7829E-04 | -1.5728E-05 | 8.7301E-07 |
| 12 | -1.6831 | 2.226E-02 | -1.5644E-02 | 5.8296E-03 | -9.879E-04 | 8.9965E-05 | -4.2214E-06 | 7.1927E-08 |
| 13 | -18.856 | 7.3434E-03 | -8.058E-03 | 2.67E-03 | -5.1101E-04 | 5.2681E-05 | -2.6716E-06 | 5.6806E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.22 | mm | 0.0169 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 42.69 deg | 3.928 | mm | 0.0786 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
