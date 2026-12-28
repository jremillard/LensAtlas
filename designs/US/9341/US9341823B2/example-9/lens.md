# Miniature camera lens, 5 elements, 2.921 mm, f/2.43

- lens: US9341823B2/example-9
- source: US9341823B2
- example: Example 9, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.921
- f_number: 2.43
- half_field_deg: 37.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 5 elements and
10 aspheric surfaces. The focal length is 2.921 mm at f/2.43, with a half field of 37.6 degrees.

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
- Half field: 37.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.165 | air | stop |
| 2 | 1.01 | 0.461 | 1.544 / 55.57 | element 1, asphere |
| 3 | -82.593 | 0.031 | air | asphere |
| 4 | -5.66 | 0.21 | 1.639 / 23.25 | element 2, asphere |
| 5 | 5.131 | 0.329 | air | asphere |
| 6 | -5.149 | 0.25 | 1.535 / 55.66 | element 3, asphere |
| 7 | -7.912 | 0.243 | air | asphere |
| 8 | -3.358 | 0.327 | 1.535 / 55.66 | element 4, asphere |
| 9 | -6.597 | 0.047 | air | asphere |
| 10 | 1.149 | 0.526 | 1.535 / 55.66 | element 5, asphere |
| 11 | 0.986 | 0.4 | air | asphere |
| 12 | infinity | 0.175 | 1.517 / 64.2 |  |
| 13 | infinity | 0.314 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -5.363E-02 | 2.613E-01 | -1.77E+00 | 3.979E+00 | -4.181E+00 | -4.355E+00 | 0 |
| 3 | 0 | -1.045E-03 | -1.957E+00 | 1.196E+01 | -4.169E+01 | 6.007E+01 | -2.533E+01 | 0 |
| 4 | -200.2 | 1.061E-01 | -1.216E+00 | 1.097E+01 | -4.178E+01 | 6.389E+01 | -2.31E+01 | 0 |
| 5 | 62.89 | 2.046E-01 | 7.893E-01 | -3.162E+00 | 1.193E+01 | -3.111E+01 | 3.811E+01 | 0 |
| 6 | 0 | -1.95E-01 | -1.227E-01 | -1.036E+01 | 7.827E+01 | -2.544E+02 | 3.999E+02 | -2.538E+02 |
| 7 | 0 | 2.149E-01 | -2.431E+00 | 3.475E+00 | 5.703E+00 | -2.509E+01 | 3.181E+01 | -1.418E+01 |
| 8 | 0.86 | 1.481E+00 | -5.268E+00 | 1.055E+01 | -1.631E+01 | 1.739E+01 | -1.098E+01 | 2.96E+00 |
| 9 | 10.33 | 8.1E-01 | -2.042E+00 | 2.374E+00 | -1.753E+00 | 7.904E-01 | -1.816E-01 | 1.241E-02 |
| 10 | -2.599 | -6.781E-01 | 4.47E-01 | -1.859E-01 | 9.474E-02 | -4.493E-02 | 1.167E-02 | -1.181E-03 |
| 11 | -4.593 | -3.599E-01 | 2.813E-01 | -1.979E-01 | 1.106E-01 | -4.088E-02 | 8.23E-03 | -6.694E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.921 | mm | 0.0117 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.6 deg | 2.3 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
