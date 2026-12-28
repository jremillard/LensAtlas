# Miniature camera lens, 6 elements, 3.86 mm, f/2.24

- lens: US10203482B2/example-1
- source: US10203482B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.86
- f_number: 2.24
- half_field_deg: 38.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 3.86 mm at f/2.24, with a half field of 38.8 degrees.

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
- Half field: 38.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.255 | air | stop |
| 2 | 1.441 | 0.555 | 1.5443 / 55.86 | element 1, asphere |
| 3 | 5.904 | 0.055 | air | asphere |
| 4 | 5.47 | 0.223 | 1.6391 / 23.25 | element 2, asphere |
| 5 | 2.486 | 0.248 | air | asphere |
| 6 | 4.087 | 0.363 | 1.5348 / 55.66 | element 3, asphere |
| 7 | 10.337 | 0.366 | air | asphere |
| 8 | -8.933 | 0.32 | 1.6391 / 23.25 | element 4, asphere |
| 9 | -165.069 | 0.163 | air | asphere |
| 10 | 11.888 | 0.5 | 1.5348 / 55.66 | element 5, asphere |
| 11 | -1.406 | 0.05 | air | asphere |
| 12 | -19.374 | 0.55 | 1.5348 / 55.66 | element 6, asphere |
| 13 | 1.094 | 0.3 | air | asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.599 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -8.069E-03 | 4.412E-02 | -1.862E-01 | 2.877E-01 | -1.942E-01 | 0 | 0 |
| 3 | 0 | -3.191E-01 | 7.599E-01 | -8.703E-01 | 3.098E-01 | 0 | 0 | 0 |
| 4 | 0 | -4.654E-01 | 1.308E+00 | -1.556E+00 | 7.29E-01 | -4.038E-02 | 0 | 0 |
| 5 | 0 | -2.766E-01 | 8.96E-01 | -1.115E+00 | 7.933E-01 | -2.012E-01 | 0 | 0 |
| 6 | 0 | -2.188E-01 | 2.427E-01 | -3.744E-01 | 4.795E-01 | -1.951E-01 | 0 | 0 |
| 7 | 0 | -1.067E-01 | -6.075E-02 | 1.274E-01 | -1.108E-01 | 7.6E-02 | 0 | 0 |
| 8 | 0 | -8.926E-02 | 2.208E-02 | -2.656E-02 | -3.513E-02 | 6.935E-02 | -3.457E-02 | 0 |
| 9 | 0 | -1.969E-01 | 2.461E-01 | -4.107E-01 | 4.723E-01 | -2.971E-01 | 9.502E-02 | -1.227E-02 |
| 10 | 0 | 1.147E-03 | -2.455E-02 | -2.126E-02 | 7.463E-03 | 0 | 0 | 0 |
| 11 | -10.05 | 9.956E-02 | -2.506E-02 | -1.478E-02 | -6.263E-03 | 1.068E-02 | -3.459E-03 | 3.508E-04 |
| 12 | 0 | -1.444E-01 | 3.814E-02 | 2.196E-02 | -1.33E-02 | 2.524E-03 | -1.657E-04 | -2.513E-07 |
| 13 | -7.747 | -1.173E-01 | 6.785E-02 | -3.201E-02 | 9.913E-03 | -1.869E-03 | 1.918E-04 | -8.111E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.86 | mm | 0.0154 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.8 deg | 3.14 | mm | 0.0628 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
