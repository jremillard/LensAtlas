# Miniature camera lens, 7 elements, 3.452 mm, f/2.01

- lens: US9110271B2/example-7
- source: US9110271B2
- example: Example 7, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.452
- f_number: 2.01
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 7 elements and
14 aspheric surfaces. The focal length is 3.452 mm at f/2.01, with a half field of 40 degrees.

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
- Half field: 40.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.12 | air | stop |
| 2 | 2.409 | 0.531 | 1.5438 / 55.57 | element 1, asphere |
| 3 | -7.584 | 0.02 | air | asphere |
| 4 | 3.487 | 0.29 | 1.6349 / 23.97 | element 2, asphere |
| 5 | 1.921 | 0.36 | air | asphere |
| 6 | -21.075 | 0.509 | 1.5346 / 56.16 | element 3, asphere |
| 7 | -3.212 | 0.025 | air | asphere |
| 8 | -9.795 | 0.3 | 1.6349 / 23.97 | element 4, asphere |
| 9 | 47.382 | 0.204 | air | asphere |
| 10 | -1.594 | 0.554 | 1.5346 / 56.16 | element 5, asphere |
| 11 | -0.855 | 0.026 | air | asphere |
| 12 | 3.668 | 0.317 | 1.6349 / 23.97 | element 6, asphere |
| 13 | 2.395 | 0.131 | air | asphere |
| 14 | 2.8544 | 0.43 | 1.5346 / 56.16 | element 7, asphere |
| 15 | 1.0356 | 0.4 | air | asphere |
| 16 | infinity | 0.21 | 1.564 / 51.3 |  |
| 17 | infinity | 0.589 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -6.534E-04 | -2.111E-02 | 3.737E-02 | -5.338E-02 | 0 | 0 | 0 |
| 3 | 0 | -1.764E-03 | 6.379E-02 | -1.818E-01 | 5.655E-02 | 0 | 0 | 0 |
| 4 | 0 | -1.274E-01 | 1.52E-01 | -2.428E-01 | 6.957E-02 | 0 | 0 | 0 |
| 5 | 0 | -1.846E-01 | 1.112E-01 | -1.432E-01 | 2.448E-02 | 0 | 0 | 0 |
| 6 | 0 | -5.965E-02 | -8.22E-02 | 1.301E-02 | 0 | 0 | 0 | 0 |
| 7 | 0 | -8.331E-02 | -4.934E-02 | 1.734E-02 | 0 | 0 | 0 | 0 |
| 8 | 0 | -1.701E-01 | 2.576E-02 | -7.037E-03 | 2.402E-03 | 0 | 0 | 0 |
| 9 | 0 | -1.195E-01 | 4.895E-02 | -3.118E-02 | 1.489E-02 | 0 | 0 | 0 |
| 10 | 0 | 8.022E-02 | 5.987E-02 | -4.834E-03 | -3.066E-03 | 0 | 0 | 0 |
| 11 | -2.79 | -9.767E-02 | 8.116E-02 | 1.606E-02 | -9.396E-03 | -2.518E-03 | 8.407E-04 | 0 |
| 12 | 0 | -4.089E-02 | -1.783E-02 | 4.733E-03 | -1.866E-03 | 3.97E-04 | 0 | 0 |
| 13 | 0 | -7.313E-02 | -6.54E-03 | 1.498E-03 | -2.527E-05 | 6.254E-05 | -1.195E-05 | 0 |
| 14 | 0 | -1.26E-01 | 2.021E-02 | 1.023E-03 | -5.93E-04 | 3.388E-05 | 3.746E-06 | -3.57E-07 |
| 15 | -5.955 | -7.527E-02 | 2.177E-02 | -3.616E-03 | 2.765E-04 | -1.611E-05 | 1.267E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.452 | mm | 0.0138 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.0 deg | 2.93 | mm | 0.0586 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
