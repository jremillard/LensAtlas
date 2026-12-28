# Miniature camera lens, 5 elements, 4.649 mm, f/2.22

- lens: US9417432B2/example-2
- source: US9417432B2
- example: Example 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.649
- f_number: 2.22
- half_field_deg: 39.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 5 elements and
10 aspheric surfaces. The focal length is 4.649 mm at f/2.22, with a half field of 39.9 degrees.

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
- Half field: 39.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.3 | air | stop |
| 2 | 1.934 | 0.598 | 1.5438 / 55.57 | element 1, asphere |
| 3 | -100 | 0.057 | air | asphere |
| 4 | 6.01 | 0.2 | 1.6349 / 23.97 | element 2, asphere |
| 5 | 2.123 | 0.432 | air | asphere |
| 6 | 15.5 | 0.814 | 1.5346 / 56.16 | element 3, asphere |
| 7 | -27.268 | 0.613 | air | asphere |
| 8 | -6.725 | 0.525 | 1.5348 / 55.66 | element 4, asphere |
| 9 | -1.345 | 0.333 | air | asphere |
| 10 | -16.563 | 0.584 | 1.5348 / 55.66 | element 5, asphere |
| 11 | 1.47 | 0.347 | air | asphere |
| 12 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.927 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.365 | 8.116E-04 | -1.139E-02 | 2.055E-03 | 6.499E-03 | -3.615E-03 | -3.282E-03 |
| 3 | 0 | -1.074E-01 | 3.583E-01 | -5.847E-01 | 5.808E-01 | -3.493E-01 | 8.928E-02 |
| 4 | 0 | -2.705E-01 | 6.893E-01 | -9.808E-01 | 8.687E-01 | -4.68E-01 | 1.148E-01 |
| 5 | -7.943 | -9.656E-02 | 3.43E-01 | -4.22E-01 | 3.137E-01 | -1.316E-01 | 2.682E-02 |
| 6 | 0 | -7.059E-02 | 5.35E-03 | 1.407E-02 | -2.185E-02 | 1.244E-02 | 0 |
| 7 | 0 | -4.105E-02 | -2.537E-02 | 1.992E-02 | -1.187E-02 | 3.485E-03 | 0 |
| 8 | 0 | 2.419E-02 | -3.206E-04 | -7.826E-03 | 2.437E-03 | -2.334E-04 | 0 |
| 9 | -2.882 | 5.149E-02 | -2.906E-02 | 1.952E-02 | -6.224E-03 | 8.984E-04 | -4.919E-05 |
| 10 | 0 | -4.29E-02 | -8.955E-03 | 8.763E-03 | -1.878E-03 | 1.733E-04 | -6.052E-06 |
| 11 | -6.712 | -4.788E-02 | 1.253E-02 | -2.566E-03 | 3.336E-04 | -2.533E-05 | 8.437E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.649 | mm | 0.0186 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.9 deg | 3.936 | mm | 0.0787 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
