# Miniature camera lens, 7 elements, 6.68 mm, f/1.64

- lens: US10191248B2/example-1
- source: US10191248B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.68
- f_number: 1.64
- half_field_deg: 37.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 7 elements and
14 aspheric surfaces. The focal length is 6.68 mm at f/1.64, with a half field of 37.2 degrees.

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
- Half field: 37.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.76 | air | stop |
| 2 | 3.162 | 1.092 | 1.5438 / 55.57 | element 1, asphere |
| 3 | -77.658 | 0.025 | air | asphere |
| 4 | 4.406 | 0.351 | 1.6391 / 23.25 | element 2, asphere |
| 5 | 2.552 | 0.864 | air | asphere |
| 6 | 34.655 | 0.609 | 1.5348 / 55.66 | element 3, asphere |
| 7 | -17.567 | 0.025 | air | asphere |
| 8 | -30.731 | 0.686 | 1.5348 / 55.66 | element 4, asphere |
| 9 | -38 | 0.614 | air | asphere |
| 10 | -11.066 | 0.642 | 1.5348 / 55.66 | element 5, asphere |
| 11 | -2.601 | 0.025 | air | asphere |
| 12 | -14.102 | 1.267 | 1.6142 / 25.58 | element 6, asphere |
| 13 | 99 | 0.469 | air | asphere |
| 14 | -99 | 0.687 | 1.5348 / 55.66 | element 7, asphere |
| 15 | 2.923 | 0.335 | air | asphere |
| 16 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 17 | infinity | 0.695 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 1.299E-03 | -5.531E-04 | 3.058E-04 | -3.081E-05 | 0 | 0 | 0 |
| 3 | 0 | 4.55E-03 | 2.091E-03 | -7.995E-04 | 6.345E-05 | 0 | 0 | 0 |
| 4 | 0 | -2.475E-02 | 1.157E-02 | -3.278E-03 | 3.003E-04 | 0 | 0 | 0 |
| 5 | 0 | -3.225E-02 | 1.215E-02 | -3.337E-03 | 3.75E-04 | 0 | 0 | 0 |
| 6 | 0 | -3.982E-03 | -2.194E-03 | 2.51E-04 | -6.792E-05 | 0 | 0 | 0 |
| 7 | 0 | -3.145E-03 | -2.506E-03 | 1.678E-04 | -1.973E-05 | 0 | 0 | 0 |
| 8 | 0 | -6.43E-03 | -3.547E-08 | 5.738E-05 | 0 | 0 | 0 | 0 |
| 9 | 0 | -8.923E-03 | -8.478E-04 | -4.465E-05 | 0 | 0 | 0 | 0 |
| 10 | 0 | -5.363E-03 | 2.89E-03 | -1.014E-03 | 6.498E-05 | 0 | 0 | 0 |
| 11 | -3.149 | 8.674E-05 | 2.087E-03 | -5.79E-04 | 4.455E-05 | 0 | 0 | 0 |
| 12 | 0 | 4.862E-03 | -6.707E-04 | -9.472E-04 | 3.047E-04 | -4.211E-05 | 2.145E-06 | 0 |
| 13 | 0 | 5.257E-03 | -4.149E-03 | 8.861E-04 | -1.126E-04 | 8.775E-06 | -3.873E-07 | 7.362E-09 |
| 14 | 0 | -2.402E-02 | 9.619E-04 | 3.871E-04 | -5.234E-05 | 2.665E-06 | -5.661E-08 | 3.397E-10 |
| 15 | -6.629 | -1.964E-02 | 2.664E-03 | -2.455E-04 | 1.429E-05 | -4.629E-07 | 6.229E-09 | -2.369E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.68 | mm | 0.0267 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.2 deg | 5.06 | mm | 0.101 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
