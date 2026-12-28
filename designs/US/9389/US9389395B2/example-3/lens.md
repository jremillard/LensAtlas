# Miniature camera lens, 4 elements, 2.83 mm, f/2.3

- lens: US9389395B2/example-3
- source: US9389395B2
- example: Example 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.83
- f_number: 2.3
- half_field_deg: 38.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 4 elements and
8 aspheric surfaces. The focal length is 2.83 mm at f/2.3, with a half field of 38.6 degrees.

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
- Half field: 38.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.14 | air | stop in the patent, stop |
| 2 | 1.189 | 0.545 | 1.5438 / 55.57 | 1 in the patent, element 1, asphere |
| 3 | -5.427 | 0.045 | air | 2 in the patent, asphere |
| 4 | -3.359 | 0.19 | 1.6349 / 23.97 | 3 in the patent, element 2, asphere |
| 5 | 7.147 | 0.461 | air | 4 in the patent, asphere |
| 6 | -2.15 | 0.729 | 1.5348 / 55.66 | 5 in the patent, element 3, asphere |
| 7 | -0.594 | 0.103 | air | 6 in the patent, asphere |
| 8 | -3.166 | 0.367 | 1.5348 / 55.66 | 7 in the patent, element 4, asphere |
| 9 | 0.821 | 0.23 | air | 8 in the patent, asphere |
| 10 | infinity | 0.21 | 1.5168 / 64.2 | 9 in the patent |
| 11 | infinity | 0.593 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -3.709E-02 | 1.364E-01 | -1.355E+00 | 3.465E+00 | -4.725E+00 | 0 | 0 |
| 3 | 0 | 2.212E-01 | -1.065E+00 | -2.899E+00 | 1.207E+01 | -1.177E+01 | 0 | 0 |
| 4 | 0 | 7.28E-01 | -2.127E+00 | -1.063E+00 | 1.167E+01 | -1.158E+01 | 0 | 0 |
| 5 | 8.324 | 6.501E-01 | -1.209E+00 | 8.995E-01 | 5.665E+00 | -2.133E+01 | 3.785E+01 | -2.623E+01 |
| 6 | 0 | -1.157E-01 | 7.07E-01 | -3.132E+00 | 5.7E+00 | -4.79E+00 | 1.101E+00 | 0 |
| 7 | -3.35 | -1.695E-01 | 1.906E-01 | -6.101E-01 | 1.029E+00 | -9.67E-01 | 6.191E-01 | -1.858E-01 |
| 8 | 2.619 | 2.269E-01 | -7.384E-01 | 9.025E-01 | -5.718E-01 | 2.135E-01 | -4.507E-02 | 4.182E-03 |
| 9 | -8.339 | -1.375E-01 | 7.422E-02 | -5.232E-02 | 3.037E-02 | -1.141E-02 | 2.29E-03 | -1.824E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.83 | mm | 0.0113 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.6 deg | 2.3 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
