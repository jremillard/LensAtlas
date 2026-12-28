# Miniature camera lens, 5 elements, 2.87 mm, f/2.43

- lens: US9575288B2/example-3
- source: US9575288B2
- example: Example 3, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.87
- f_number: 2.43
- half_field_deg: 38.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 5 elements and
10 aspheric surfaces. The focal length is 2.87 mm at f/2.43, with a half field of 38.4 degrees.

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
- Half field: 38.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.12 | air | stop |
| 2 | 1.217 | 0.398 | 1.544 / 55.57 | element 1, asphere |
| 3 | -11.026 | 0.025 | air | asphere |
| 4 | 18.803 | 0.23 | 1.635 / 23.97 | element 2, asphere |
| 5 | 1.895 | 0.244 | air | asphere |
| 6 | 4.579 | 0.268 | 1.544 / 55.57 | element 3, asphere |
| 7 | 5.612 | 0.318 | air | asphere |
| 8 | -13.652 | 0.366 | 1.544 / 55.57 | element 4, asphere |
| 9 | -1.186 | 0.303 | air | asphere |
| 10 | -32.328 | 0.319 | 1.535 / 56.16 | element 5, asphere |
| 11 | 1.08 | 0.13 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.538 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -2.363E-02 | -1.964E-01 | 5.783E-01 | -1.515E+00 | 0 | 0 | 0 |
| 3 | 0 | 1.721E-01 | -3.654E-01 | -9.929E-01 | 9.838E-01 | 0 | 0 | 0 |
| 4 | 0 | 1.735E-01 | 2.194E-01 | -2.366E+00 | 3.204E+00 | 0 | 0 | 0 |
| 5 | 4.884 | -7.584E-02 | 3.681E-01 | -8.029E-01 | 4.585E-01 | 0 | 0 | 0 |
| 6 | 0 | -3.923E-01 | 1.87E-01 | 3.952E-01 | 0 | 0 | 0 | 0 |
| 7 | 0 | -4.115E-01 | 2.024E-01 | -4.073E-01 | 8.494E-01 | -4.706E-02 | 0 | 0 |
| 8 | 0 | 1.3E-01 | -2.502E-01 | -2.81E-02 | 0 | 0 | 0 | 0 |
| 9 | -7.676 | -1.524E-03 | 3.748E-01 | -6.173E-01 | 3.694E-01 | -8.437E-02 | 0 | 0 |
| 10 | -69.83 | -3.372E-01 | 2.256E-01 | -6.736E-02 | 8.398E-03 | 0 | 0 | 0 |
| 11 | -7.567 | -2.223E-01 | 1.509E-01 | -7.816E-02 | 2.248E-02 | -3.383E-03 | 1.381E-04 | 2.075E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.87 | mm | 0.0115 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.81 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.4 deg | 2.3 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
