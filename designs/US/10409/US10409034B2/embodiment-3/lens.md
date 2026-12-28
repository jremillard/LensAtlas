# Miniature camera lens, 6 elements, 4.449 mm, f/2.2

- lens: US10409034B2/embodiment-3
- source: US10409034B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.449
- f_number: 2.2
- half_field_deg: 41.22
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.449 mm at f/2.2, with a half field of
41.22 degrees.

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
- Half field: 41.22 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.2 | air | stop in the patent, stop |
| 2 | 1.715 | 0.591 | 1.5439 / 55.95 | 1 in the patent, element 1, asphere |
| 3 | 10.367 | 0.049 | air | 2 in the patent, asphere |
| 4 | 6.178 | 0.27 | 1.6448 / 22.44 | 3 in the patent, element 2, asphere |
| 5 | 2.878 | 0.471 | air | 4 in the patent, asphere |
| 6 | -472.983 | 0.531 | 1.5439 / 55.95 | 5 in the patent, element 3, asphere |
| 7 | -5.918 | 0.232 | air | 6 in the patent, asphere |
| 8 | -3.746 | 0.413 | 1.6355 / 23.97 | 7 in the patent, element 4, asphere |
| 9 | -10.573 | 0.313 | air | 8 in the patent, asphere |
| 10 | 3.18 | 0.442 | 1.741 / 52.64 | 9 in the patent, element 5, asphere |
| 11 | -116.617 | 0.892 | air | 10 in the patent, asphere |
| 12 | -1.441 | 0.294 | 1.713 / 53.87 | 11 in the patent, element 6, asphere |
| 13 | -5.749 | 0.35 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.142 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.30389 | 5.865E-03 | 5.6878E-04 | -1.8042E-02 | 3.9165E-03 | -4.1161E-03 | 6.7343E-03 | -1.0287E-02 |
| 3 | 44.281 | -1.2423E-01 | 1.1177E-01 | -3.7383E-02 | -4.1406E-02 | 3.9467E-03 | 7.2832E-03 | -1.4124E-03 |
| 4 | 24.467 | -1.4087E-01 | 1.8551E-01 | -6.4125E-02 | -3.2558E-02 | 4.1102E-03 | 1.1943E-02 | -7.7114E-04 |
| 5 | 4.9734 | -4.3848E-02 | 8.8717E-02 | -4.1824E-02 | 1.2612E-02 | -2.2376E-02 | 5.3579E-02 | -3.1732E-02 |
| 6 | 0 | -7.2178E-02 | -1.6962E-02 | -1.3355E-02 | -2.0896E-02 | 2.8517E-02 | -1.9807E-02 | 1.5486E-02 |
| 7 | -37.225 | -7.5194E-02 | -2.7516E-02 | 6.9807E-03 | 6.2386E-03 | -1.3249E-02 | 7.9794E-03 | -7.0905E-04 |
| 8 | -37.774 | -1.1437E-01 | 7.6572E-02 | -1.5052E-02 | -4.5779E-04 | 2.2207E-03 | -1.2949E-03 | 1.796E-04 |
| 9 | -9.4587 | -1.1773E-01 | 5.8477E-02 | -1.0497E-03 | -2.068E-03 | -3.081E-04 | 1.1337E-04 | -2.0147E-06 |
| 10 | -1.2292 | -5.8477E-02 | 8.6225E-04 | -2.9036E-04 | -9.19E-04 | 5.9285E-04 | -1.9204E-04 | 2.3038E-05 |
| 11 | 0 | 2.8401E-02 | -3.0672E-02 | 8.9526E-03 | -1.6183E-03 | 1.7778E-04 | -1.411E-05 | 8.5773E-07 |
| 12 | -1.5648 | 2.352E-02 | -1.5564E-02 | 5.8204E-03 | -9.9131E-04 | 8.9466E-05 | -4.2384E-06 | 8.5849E-08 |
| 13 | -18.645 | 3.804E-03 | -8.2471E-03 | 2.6979E-03 | -5.1284E-04 | 5.2829E-05 | -2.6883E-06 | 6.0305E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.449 | mm | 0.0178 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.22 deg | 3.928 | mm | 0.0786 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
