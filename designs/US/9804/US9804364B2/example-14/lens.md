# Miniature camera lens, 6 elements, 3.407 mm, f/2.25

- lens: US9804364B2/example-14
- source: US9804364B2
- example: Example 14, TABLE-US-00014 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.407
- f_number: 2.25
- half_field_deg: 40.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Image pickup lens". It has 6 elements
and 12 aspheric surfaces. The focal length is 3.407 mm at f/2.25, with a half field of 40.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3.087 | 0.35 | 1.5348 / 55.66 | element 1, asphere |
| 2 | -2.196 | 0.025 | air | asphere |
| 3 | infinity | 0.06 | air | stop |
| 4 | 2.246 | 0.738 | 1.5348 / 55.66 | element 2, asphere |
| 5 | -5.122 | 0.206 | air | asphere |
| 6 | -2.265 | 0.22 | 1.6349 / 23.97 | element 3, asphere |
| 7 | -6.043 | 0.288 | air | asphere |
| 8 | -20.851 | 0.483 | 1.5438 / 55.57 | element 4, asphere |
| 9 | -4.027 | 0.183 | air | asphere |
| 10 | -1.807 | 0.711 | 1.6142 / 25.58 | element 5, asphere |
| 11 | -1.297 | 0.047 | air | asphere |
| 12 | 6.19 | 0.774 | 1.6142 / 25.58 | element 6, asphere |
| 13 | 1.176 | 0.29 | air | asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.428 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -8.829E-02 | 5.681E-02 | -2.68E-02 | 3.073E-02 | -1.77E-02 | 4.523E-03 | 0 |
| 2 | 0 | -1.267E-02 | 1.221E-02 | 1.892E-02 | 0 | 0 | 0 | 0 |
| 4 | 0 | 2.939E-02 | -1.948E-02 | -4.638E-02 | 0 | 0 | 0 | 0 |
| 5 | -46.49 | -2.237E-01 | -4.588E-02 | 2.215E-01 | -1.445E-01 | 1.533E-02 | 2.98E-03 | 3.712E-04 |
| 6 | 1.256 | -2.829E-01 | 3.552E-01 | 1.125E-01 | -1.84E-01 | 3.501E-02 | 1.028E-02 | 4.907E-04 |
| 7 | 0 | -1.643E-01 | 2.857E-01 | 1.984E-02 | -2.044E-01 | 1.561E-01 | -3.104E-02 | -2.628E-04 |
| 8 | 0 | -7.447E-02 | -1.123E-01 | 1.666E-01 | -1.725E-01 | 4.868E-02 | 2.563E-02 | 3.575E-04 |
| 9 | 9.188 | -6.094E-02 | 1.883E-02 | -1.224E-02 | -3.312E-03 | -6.852E-03 | 5.909E-03 | 7.979E-06 |
| 10 | 1.181 | 6.994E-02 | -4.09E-02 | 2.777E-02 | -5.877E-03 | -7.23E-03 | 5.464E-03 | 5.198E-05 |
| 11 | -0.4577 | 1.523E-01 | -1.523E-01 | 1.097E-01 | -5.331E-02 | 1.535E-02 | -1.272E-03 | -1.67E-06 |
| 12 | 1.039 | -1.859E-01 | 2.083E-02 | -1.927E-02 | 1.205E-02 | -3.271E-03 | 5.442E-04 | -1.275E-05 |
| 13 | -5.683 | -7.655E-02 | 3.04E-02 | -1.144E-02 | 3.031E-03 | -5.277E-04 | 5.271E-05 | -2.263E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.407 | mm | 0.0136 | printed | TABLE-US-00014 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.1 deg | 2.934 | mm | 0.0587 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
