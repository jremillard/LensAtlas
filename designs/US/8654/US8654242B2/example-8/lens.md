# Miniature camera lens, 4 elements, 3.83 mm, f/2.8

- lens: US8654242B2/example-8
- source: US8654242B2
- example: Numerical Example 8, TABLE-US-00008 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.83
- f_number: 2.8
- half_field_deg: 37.56
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Single-focus optical system,
image pickup device, and digital apparatus". It has 4 elements and 8 aspheric surfaces. The focal
length is 3.83 mm at f/2.8, with a half field of 37.56 degrees.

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
- Half field: 37.565 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.05 | air | stop |
| 2 | 3.182 | 0.668 | 1.5447 / 56.15 | element 1, asphere |
| 3 | -2.913 | 0.05 | air | asphere |
| 4 | 3.967 | 0.3 | 1.632 / 23.41 | element 2, asphere |
| 5 | 1.575 | 0.879 | air | asphere |
| 6 | -9.756 | 1.02 | 1.5447 / 56.15 | element 3, asphere |
| 7 | -1.928 | 0.435 | air | asphere |
| 8 | 1.186 | 0.4 | 1.5447 / 56.15 | element 4, asphere |
| 9 | 0.75 | 0.8 | air | asphere |
| 10 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 11 | infinity | 0.298 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -4.5758 | -2.8424E-02 | -3.9239E-02 | -1.2479E-02 | 1.4456E-02 | -2.1717E-02 |
| 3 | -0.74241 | -2.7292E-02 | -7.6425E-03 | -1.8638E-02 | 1.0818E-02 | -9.7311E-03 |
| 4 | -14.695 | -5.9815E-02 | 7.3392E-02 | -2.6102E-03 | -1.3526E-02 | 4.2023E-03 |
| 5 | -5.2113 | 2.6371E-02 | 4.6057E-03 | 1.1422E-02 | -3.2746E-03 | -5.12E-04 |
| 6 | 30 | 3.0411E-02 | -3.886E-02 | 1.5273E-02 | -2.4488E-03 | -5.4631E-04 |
| 7 | -0.99516 | 1.4879E-03 | 1.148E-02 | -1.5562E-02 | 6.2762E-03 | -9.6329E-04 |
| 8 | -4.4069 | -1.3395E-01 | 3.2661E-02 | -5.1361E-03 | 7.1764E-04 | -5.5404E-05 |
| 9 | -2.7724 | -9.4378E-02 | 2.9651E-02 | -6.0688E-03 | 6.8145E-04 | -3.1543E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.83 | mm | 0.0153 | printed | TABLE-US-00008 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.297 | mm | 0.006 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
