# Miniature camera lens, 6 elements, 3.86 mm, f/2.2

- lens: US10203482B2/example-9
- source: US10203482B2
- example: Example 9, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.86
- f_number: 2.2
- half_field_deg: 38.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 3.86 mm at f/2.2, with a half field of 38.8 degrees.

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
| 1 | infinity | -0.27 | air | stop |
| 2 | 1.418 | 0.605 | 1.5443 / 55.86 | element 1, asphere |
| 3 | 6.949 | 0.032 | air | asphere |
| 4 | 9.339 | 0.223 | 1.6391 / 23.25 | element 2, asphere |
| 5 | 3.376 | 0.307 | air | asphere |
| 6 | 8.309 | 0.36 | 1.5348 / 55.66 | element 3, asphere |
| 7 | 21.223 | 0.335 | air | asphere |
| 8 | -5.882 | 0.32 | 1.6391 / 23.25 | element 4, asphere |
| 9 | -14.711 | 0.119 | air | asphere |
| 10 | 11.304 | 0.523 | 1.5348 / 55.66 | element 5, asphere |
| 11 | -1.329 | 0.062 | air | asphere |
| 12 | -12.951 | 0.508 | 1.5348 / 55.66 | element 6, asphere |
| 13 | 1.06 | 0.3 | air | asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.596 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.9531 | 3.395E-02 | 6.286E-02 | -2.029E-01 | 3.16E-01 | -2.175E-01 | 0 | 0 |
| 3 | 0 | -3.642E-01 | 8.69E-01 | -1.054E+00 | 4.108E-01 | 0 | 0 | 0 |
| 4 | 0 | -3.934E-01 | 1.136E+00 | -1.318E+00 | 5.291E-01 | 5.611E-02 | 0 | 0 |
| 5 | 0 | -1.082E-01 | 5.019E-01 | -5.123E-01 | 2.587E-01 | 6.857E-02 | 0 | 0 |
| 6 | 0 | -1.828E-01 | 6.653E-02 | -8.182E-02 | 7.324E-02 | 6.212E-02 | 0 | 0 |
| 7 | 0 | -1.166E-01 | -1.224E-01 | 2.065E-01 | -2.23E-01 | 1.464E-01 | 0 | 0 |
| 8 | 0 | -5.136E-02 | -5.208E-02 | 4.408E-02 | -1.32E-01 | 1.448E-01 | -4.854E-02 | 0 |
| 9 | 0 | -1.435E-01 | 1.393E-01 | -2.507E-01 | 2.88E-01 | -1.715E-01 | 5.253E-02 | -6.757E-03 |
| 10 | 0 | -5.24E-03 | -1.902E-02 | -2.17E-02 | 7.136E-03 | 0 | 0 | 0 |
| 11 | -9.435 | 8.597E-02 | -1.548E-02 | -1.697E-02 | -6.481E-03 | 1.079E-02 | -3.443E-03 | 3.457E-04 |
| 12 | 0 | -1.465E-01 | 3.878E-02 | 2.208E-02 | -1.329E-02 | 2.515E-03 | -1.661E-04 | -1.454E-07 |
| 13 | -7.741 | -1.203E-01 | 6.928E-02 | -3.218E-02 | 9.897E-03 | -1.866E-03 | 1.92E-04 | -8.138E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.86 | mm | 0.0154 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.8 deg | 3.14 | mm | 0.0628 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
