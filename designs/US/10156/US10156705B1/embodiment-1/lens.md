# Miniature camera lens, 6 elements, 4.467 mm, f/2.2

- lens: US10156705B1/embodiment-1
- source: US10156705B1
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.467
- f_number: 2.2
- half_field_deg: 41.12
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC TECHNOLOGIES PTE. LTD. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.467 mm at f/2.2, with a half field of
41.12 degrees.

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
- Half field: 41.125 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.2 | air | stop in the patent, stop |
| 2 | 1.706 | 0.594 | 1.5439 / 55.95 | 1 in the patent, element 1, asphere |
| 3 | 9.923 | 0.049 | air | 2 in the patent, asphere |
| 4 | 6.143 | 0.272 | 1.6448 / 22.44 | 3 in the patent, element 2, asphere |
| 5 | 2.874 | 0.477 | air | 4 in the patent, asphere |
| 6 | -102.719 | 0.496 | 1.5439 / 55.95 | 5 in the patent, element 3, asphere |
| 7 | -6.376 | 0.241 | air | 6 in the patent, asphere |
| 8 | -3.768 | 0.39 | 1.6355 / 23.97 | 7 in the patent, element 4, asphere |
| 9 | -9.945 | 0.322 | air | 8 in the patent, asphere |
| 10 | 3.192 | 0.463 | 1.713 / 53.87 | 9 in the patent, element 5, asphere |
| 11 | 1034.207 | 0.92 | air | 10 in the patent, asphere |
| 12 | -1.397 | 0.25 | 1.5352 / 56.12 | 11 in the patent, element 6, asphere |
| 13 | -8.262 | 0.35 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.165 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.29548 | 6.1024E-03 | 7.7318E-04 | -1.7171E-02 | 4.3042E-03 | -4.3389E-03 | 6.3616E-03 | -9.9233E-03 |
| 3 | 44.08 | -1.242E-01 | 1.1162E-01 | -3.7512E-02 | -4.1351E-02 | 4.1382E-03 | 7.1324E-03 | -1.4278E-03 |
| 4 | 24.451 | -1.4098E-01 | 1.8508E-01 | -6.4675E-02 | -3.2846E-02 | 4.054E-03 | 1.2035E-02 | -6.9269E-04 |
| 5 | 5.0169 | -4.437E-02 | 8.8341E-02 | -4.1014E-02 | 1.2408E-02 | -2.4266E-02 | 5.2107E-02 | -2.9581E-02 |
| 6 | 0 | -7.2755E-02 | -1.8135E-02 | -1.2091E-02 | -1.9138E-02 | 2.9095E-02 | -2.0389E-02 | 1.4717E-02 |
| 7 | -49.006 | -7.3862E-02 | -2.7195E-02 | 7.1416E-03 | 6.3695E-03 | -1.3125E-02 | 8.0858E-03 | -6.5173E-04 |
| 8 | -38.518 | -1.1547E-01 | 7.6259E-02 | -1.5141E-02 | -4.6834E-04 | 2.2267E-03 | -1.2921E-03 | 1.798E-04 |
| 9 | -7.5846 | -1.1808E-01 | 5.8322E-02 | -1.0805E-03 | -2.0733E-03 | -3.0857E-04 | 1.1375E-04 | -1.6347E-06 |
| 10 | -1.3884 | -5.9061E-02 | 1E-03 | -2.3297E-04 | -9.0389E-04 | 5.936E-04 | -1.9188E-04 | 2.3173E-05 |
| 11 | 0 | 2.8076E-02 | -3.0748E-02 | 8.9538E-03 | -1.6155E-03 | 1.7762E-04 | -1.4343E-05 | 7.7799E-07 |
| 12 | -1.597 | 2.38E-02 | -1.5543E-02 | 5.8218E-03 | -9.9123E-04 | 8.9466E-05 | -4.2396E-06 | 8.5576E-08 |
| 13 | -42.076 | 3.6974E-03 | -8.2744E-03 | 2.6954E-03 | -5.1304E-04 | 5.2813E-05 | -2.6895E-06 | 6.0223E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.467 | mm | 0.0179 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.125 deg | 3.928 | mm | 0.0786 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
