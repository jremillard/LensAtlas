# Miniature camera lens, 5 elements, 4.553 mm, f/2.04

- lens: US9417432B2/example-7
- source: US9417432B2
- example: Example 7, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.553
- f_number: 2.04
- half_field_deg: 39
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 5 elements and
10 aspheric surfaces. The focal length is 4.553 mm at f/2.04, with a half field of 39 degrees.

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
- Half field: 39.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.34 | air | stop |
| 2 | 1.97 | 0.751 | 1.5438 / 55.57 | element 1, asphere |
| 3 | -5.52 | 0.027 | air | asphere |
| 4 | -100 | 0.2 | 1.6349 / 23.97 | element 2, asphere |
| 5 | 2.455 | 0.485 | air | asphere |
| 6 | 38.581 | 0.707 | 1.5346 / 56.16 | element 3, asphere |
| 7 | -18.504 | 0.645 | air | asphere |
| 8 | 61.924 | 0.572 | 1.5348 / 55.66 | element 4, asphere |
| 9 | -2.215 | 0.541 | air | asphere |
| 10 | 90.341 | 0.502 | 1.5348 / 55.66 | element 5, asphere |
| 11 | 1.523 | 0.32 | air | asphere |
| 12 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.588 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 5.259E-03 | -1.693E-03 | -7.669E-03 | 1.418E-02 | -7.336E-03 | 0 | 0 |
| 3 | 0 | 1.809E-01 | -2.948E-01 | 3.757E-01 | -2.752E-01 | 7.485E-02 | 0 | 0 |
| 4 | 0 | 7.803E-02 | -1.536E-01 | 2.837E-01 | -2.602E-01 | 8.219E-02 | 0 | 0 |
| 5 | 0 | -7.981E-02 | 1.082E-01 | -3.041E-02 | -2.765E-02 | 1.875E-02 | 0 | 0 |
| 6 | 0 | -6.016E-02 | -1.691E-02 | 3.888E-02 | -2.942E-02 | 1.076E-02 | 0 | 0 |
| 7 | 0 | -4.344E-02 | -3.061E-02 | 2.961E-02 | -1.435E-02 | 3.43E-03 | 0 | 0 |
| 8 | 0 | 3.916E-02 | -3.532E-02 | 1.142E-02 | -2.645E-03 | 2.651E-04 | 0 | 0 |
| 9 | -6.693 | 3.208E-02 | -1.721E-02 | 5.612E-03 | -1.128E-03 | 1.326E-04 | -7.226E-06 | 0 |
| 10 | 0 | -1.249E-01 | 3.231E-02 | -2.817E-03 | 8.737E-05 | -2.188E-05 | 4.143E-06 | -2.108E-07 |
| 11 | -5.759 | -7.037E-02 | 2.466E-02 | -6.182E-03 | 1.036E-03 | -1.112E-04 | 6.733E-06 | -1.706E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.553 | mm | 0.0182 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.0 deg | 3.744 | mm | 0.0749 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
