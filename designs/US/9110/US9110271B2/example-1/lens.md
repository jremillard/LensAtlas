# Miniature camera lens, 7 elements, 6.76 mm, f/2.4

- lens: US9110271B2/example-1
- source: US9110271B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.76
- f_number: 2.4
- half_field_deg: 41.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 7 elements and
14 aspheric surfaces. The focal length is 6.76 mm at f/2.4, with a half field of 41.2 degrees.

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
- Half field: 41.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.15 | air | stop |
| 2 | 5.902 | 0.76 | 1.5438 / 55.57 | element 1, asphere |
| 3 | -13.378 | 0.04 | air | asphere |
| 4 | 4.196 | 0.576 | 1.6142 / 25.58 | element 2, asphere |
| 5 | 2.657 | 0.692 | air | asphere |
| 6 | 28.468 | 1.381 | 1.5438 / 55.57 | element 3, asphere |
| 7 | -5 | 0.093 | air | asphere |
| 8 | -7.763 | 0.7 | 1.6142 / 25.58 | element 4, asphere |
| 9 | 36.656 | 0.389 | air | asphere |
| 10 | -4.775 | 1.27 | 1.5346 / 56.16 | element 5, asphere |
| 11 | -1.976 | 0.053 | air | asphere |
| 12 | 14.503 | 0.79 | 1.6142 / 25.58 | element 6, asphere |
| 13 | 7.785 | 0.402 | air | asphere |
| 14 | 6.1147 | 1 | 1.5346 / 56.16 | element 7, asphere |
| 15 | 2.1731 | 0.8 | air | asphere |
| 16 | infinity | 0.3 | 1.564 / 51.3 |  |
| 17 | infinity | 0.834 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 4.733E-04 | -1.803E-04 | -1.476E-04 | 2.594E-05 | 0 | 0 | 0 |
| 3 | 0 | 7.844E-03 | 5.631E-04 | -1.398E-03 | 2.751E-04 | 0 | 0 | 0 |
| 4 | 0 | -1.319E-02 | 5.781E-03 | -2.083E-03 | 2.493E-04 | 0 | 0 | 0 |
| 5 | 0 | -2.924E-02 | 7.339E-03 | -1.724E-03 | 1.331E-04 | 0 | 0 | 0 |
| 6 | 0 | -2.453E-03 | -1.303E-03 | 3.33E-04 | 0 | 0 | 0 | 0 |
| 7 | 0 | -1.052E-03 | -1.235E-03 | 7.037E-05 | 0 | 0 | 0 | 0 |
| 8 | 0 | -1.594E-02 | 1.226E-03 | 1.055E-04 | -1.756E-05 | 0 | 0 | 0 |
| 9 | 0 | -1.427E-02 | 1.694E-03 | -1.569E-04 | 8.62E-06 | 0 | 0 | 0 |
| 10 | 0 | 3.293E-03 | 1.077E-03 | -1.025E-04 | 2.582E-06 | 0 | 0 | 0 |
| 11 | -2.678 | -8.922E-03 | 1.393E-03 | 9.563E-05 | -1.118E-05 | -6.577E-07 | 6.246E-08 | 0 |
| 12 | 0 | 7.763E-04 | -4.5E-04 | 2.34E-05 | -2.545E-06 | 1.037E-07 | 0 | 0 |
| 13 | 0 | -2.354E-03 | -1.456E-04 | 3.43E-06 | -1.713E-07 | 2.734E-08 | -7.675E-10 | 0 |
| 14 | 0 | -1.419E-02 | 5.646E-04 | 6.271E-06 | -9.263E-07 | 1.374E-08 | 2.642E-10 | -6.317E-12 |
| 15 | -4.569 | -7.74E-03 | 4.746E-04 | -2E-05 | 4.987E-07 | -8.5E-09 | 9.622E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.76 | mm | 0.027 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.2 deg | 5.99 | mm | 0.12 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
