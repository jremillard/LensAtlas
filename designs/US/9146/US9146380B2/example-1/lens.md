# Miniature camera lens, 7 elements, 9.57 mm, f/2.4

- lens: US9146380B2/example-1
- source: US9146380B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.57
- f_number: 2.4
- half_field_deg: 32.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 7 elements and
14 aspheric surfaces. The focal length is 9.57 mm at f/2.4, with a half field of 32.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.318 | 1.213 | 1.5346 / 56.1 | element 1, asphere |
| 2 | -39.261 | -0.025 | air | asphere |
| 3 | infinity | 0.116 | air | stop |
| 4 | 33.984 | 0.298 | 1.6355 / 24 | element 2, asphere |
| 5 | 6.127 | 0.059 | air | asphere |
| 6 | 10.639 | 0.655 | 1.5346 / 56.1 | element 3, asphere |
| 7 | -62.349 | 0.949 | air | asphere |
| 8 | -3.442 | 0.562 | 1.6355 / 24 | element 4, asphere |
| 9 | -3.467 | 0.098 | air | asphere |
| 10 | -42.006 | 0.647 | 1.6355 / 24 | element 5, asphere |
| 11 | 13.772 | 0.571 | air | asphere |
| 12 | 9.539 | 1.099 | 1.5346 / 56.1 | element 6, asphere |
| 13 | 6.64 | 0.526 | air | asphere |
| 14 | 12.045 | 1.544 | 1.5346 / 56.1 | element 7, asphere |
| 15 | 4.642 | 0.44 | air | asphere |
| 16 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 17 | infinity | 1.063 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -2.995E-03 | -1.855E-04 | -2.472E-04 | -3.907E-06 | -5.27E-07 | 2.761E-07 | -1.217E-09 |
| 2 | 0 | 1.174E-02 | -1.391E-02 | 5.212E-03 | -9.563E-04 | 7.839E-05 | -2.213E-06 | 5.641E-08 |
| 4 | 0 | 1.333E-02 | -2.008E-02 | 7.838E-03 | -1.302E-03 | 7.691E-05 | 5.904E-07 | -5.003E-07 |
| 5 | 0 | 6.851E-03 | -1.313E-02 | 3.616E-03 | -2.531E-04 | -2.37E-05 | -1E-05 | 1.564E-06 |
| 6 | 0 | 1.103E-02 | -2.591E-03 | 1.17E-03 | -4.329E-05 | -5.911E-06 | 2.463E-06 | -1.368E-06 |
| 7 | 0 | -1.065E-03 | 2.211E-03 | 8.593E-04 | -4.613E-04 | 7.895E-05 | 7.22E-06 | -5.043E-06 |
| 8 | 0 | -1.547E-02 | 2.513E-03 | -2.149E-05 | -2.485E-04 | -1.856E-05 | 1.073E-07 | 1.527E-06 |
| 9 | 0 | -6.92E-03 | 1.871E-03 | 8.894E-05 | 1.388E-06 | -2.97E-05 | -1.02E-06 | 2.309E-06 |
| 10 | 0 | -8.23E-03 | -9.253E-04 | -7.779E-06 | 6.194E-06 | -1.505E-06 | 5.207E-07 | -3.481E-08 |
| 11 | 0 | -1.02E-02 | -6.061E-04 | 1.202E-04 | 1.683E-06 | 1.154E-07 | -4.525E-08 | 7.646E-11 |
| 12 | 0 | -1.374E-02 | -3.962E-04 | -3.784E-05 | -2.372E-06 | 1.515E-07 | 2.223E-08 | -2.404E-09 |
| 13 | 0 | -1.172E-02 | 2.665E-05 | 2.272E-05 | -1.026E-06 | -5.26E-09 | 1.463E-09 | -2.585E-11 |
| 14 | 0 | -2.216E-02 | 1.317E-03 | -2.194E-05 | -2.47E-07 | 6.753E-10 | 1.105E-10 | 1.524E-11 |
| 15 | -15.51 | -9.918E-03 | 3.875E-04 | -1.268E-05 | 1.234E-07 | 9.762E-09 | -5.202E-10 | 6.871E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.57 | mm | 0.0383 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
