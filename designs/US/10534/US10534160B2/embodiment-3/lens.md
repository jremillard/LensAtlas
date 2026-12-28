# Miniature camera lens, 6 elements, 4.206 mm, f/2.2

- lens: US10534160B2/embodiment-3
- source: US10534160B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.206
- f_number: 2.2
- half_field_deg: 42.62
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.206 mm at f/2.2, with a half field of
42.62 degrees.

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
- Half field: 42.625 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.2 | air | stop in the patent, stop |
| 2 | 1.905 | 0.687 | 1.5439 / 55.95 | 1 in the patent, element 1, asphere |
| 3 | 5.463 | 0.072 | air | 2 in the patent, asphere |
| 4 | 5.409 | 0.243 | 2.1019 / 16.79 | 3 in the patent, element 2, asphere |
| 5 | 3.61 | 0.304 | air | 4 in the patent, asphere |
| 6 | -45.865 | 0.579 | 1.5439 / 55.95 | 5 in the patent, element 3, asphere |
| 7 | -4.296 | 0.306 | air | 6 in the patent, asphere |
| 8 | -4.41 | 0.167 | 1.6355 / 23.97 | 7 in the patent, element 4, asphere |
| 9 | -6.857 | 0.266 | air | 8 in the patent, asphere |
| 10 | 2.959 | 0.426 | 1.713 / 53.87 | 9 in the patent, element 5, asphere |
| 11 | -41.658 | 0.791 | air | 10 in the patent, asphere |
| 12 | -1.37 | 0.2 | 1.5352 / 56.12 | 11 in the patent, element 6, asphere |
| 13 | -9.017 | 0.35 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.541 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.14509 | 7.8791E-03 | -6.9577E-03 | -7.8073E-04 | 1.2129E-02 | -9.3329E-03 | 4.0385E-03 | -2.1152E-03 |
| 3 | 18.401 | -1.4047E-01 | 1.2083E-01 | -2.6141E-02 | -3.1095E-02 | 1.4784E-02 | 1.4707E-02 | 2.7979E-04 |
| 4 | 22.057 | -1.4221E-01 | 1.5095E-01 | -6.3067E-02 | -1.9873E-02 | 1.4635E-02 | 1.3463E-02 | -7.8954E-03 |
| 5 | 4.6525 | -6.521E-02 | 9.4073E-02 | -2.675E-02 | 8.875E-03 | -4.0819E-02 | 3.8665E-02 | -8.3087E-03 |
| 6 | 0 | -7.2313E-02 | 1.9564E-03 | 1.1052E-03 | -1.4803E-02 | 2.4678E-02 | -2.3595E-02 | 1.4223E-02 |
| 7 | 2.7047 | -7.7055E-02 | -1.6546E-02 | 4.0035E-03 | 1.2133E-03 | -1.1949E-02 | 9.759E-03 | -2.2882E-03 |
| 8 | -62.403 | -1.2295E-01 | 7.0716E-02 | -1.404E-02 | -8.95E-05 | 2.4939E-03 | -1.277E-03 | 1.7418E-04 |
| 9 | -0.84957 | -1.2493E-01 | 6.0387E-02 | -9.4923E-04 | -2.1512E-03 | -3.4343E-04 | 1.1524E-04 | 4.2929E-06 |
| 10 | -0.80196 | -5.9028E-02 | -6.1532E-04 | -4.3211E-04 | -9.3462E-04 | 5.8464E-04 | -1.9039E-04 | 2.4038E-05 |
| 11 | -22817 | 3.2236E-02 | -3.196E-02 | 9.0163E-03 | -1.5434E-03 | 1.7967E-04 | -1.5653E-05 | 8.5573E-07 |
| 12 | -1.6666 | 2.1588E-02 | -1.571E-02 | 5.8206E-03 | -9.891E-04 | 9.0031E-05 | -4.1529E-06 | 1.0974E-07 |
| 13 | -356.99 | 5.767E-03 | -8.3679E-03 | 2.6443E-03 | -5.1185E-04 | 5.2747E-05 | -2.6578E-06 | 5.8374E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.206 | mm | 0.0168 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 42.625 deg | 3.928 | mm | 0.0786 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
