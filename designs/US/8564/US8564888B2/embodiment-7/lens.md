# Zoom lens, 7 elements, 4.526 to 12.878 mm, f/3.59 to 5.13

- lens: US8564888B2/embodiment-7
- source: US8564888B2
- example: Numerical Embodiment 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.526 to 12.878
- f_number: 3.59 to 5.13
- half_field_deg: 36.39 to 12.33
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Variable power optical system and image pickup
apparatus having the same". It has 7 elements and 9 aspheric surfaces. The focal length is 4.526 to
12.878 mm at f/3.59 to 5.13, with a half field of 36.39 to 12.33 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d11 |
|---|---|---|---|---|---|---|
| 1 | 4.526 | 3.59 | 36.391 | 4.309 | 1.296 | 1.114 |
| 2 | 7.64 | 5.05 | 21.9075 | 2.213 | 1.055 | 3.457 |
| 3 | 12.878 | 5.131 | 12.3295 | 0.196 | 4.311 | 2.22 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -11.1356 | 0.4975 | 1.76802 / 49.24 | element 1, asphere |
| 2 | 4.3635 | 0.2782 | 1.68086 / 20.03 | element 2, conic |
| 3 | 13.0403 | d3 | air | asphere |
| 4 | 2.4354 | 1.1497 | 1.6935 / 53.21 | element 3, asphere |
| 5 | -10.2972 | 0.0965 | air | asphere |
| 6 | infinity | 0.1122 | air | stop |
| 7 | 6.9467 | 0.6344 | 1.76802 / 49.24 | element 4, asphere |
| 8 | -10.0264 | 0.3871 | 1.84666 / 23.78 | element 5 |
| 9 | 2.7369 | d9 | air | asphere |
| 10 | -1593.9529 | 0.4096 | 1.58913 / 61.14 | element 6, asphere |
| 11 | 7.2355 | d11 | air | asphere |
| 12 | -7.0449 | 1.0575 | 1.92286 / 20.88 | element 7, conic |
| 13 | -3.9192 | 0.875 | air | asphere |
| 14 | infinity | 0.3796 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -43.263 | -1.24712E-02 | 1.73364E-03 | -6.78483E-05 |
| 2 | -13.143 | 0 | 0 | 0 |
| 3 | 11.728 | -8.61588E-03 | 1.31833E-03 | 3.44649E-05 |
| 4 | -1.81 | 1.4747E-02 | 1.63827E-03 | 1.52183E-04 |
| 5 | 10.732 | 1.76981E-02 | -3.95829E-03 | 3.18646E-04 |
| 7 | -0.652 | 6.62402E-03 | -8.64488E-03 | -8.05063E-04 |
| 9 | 3.404 | -4.48263E-03 | -5.81944E-03 | -5.8617E-03 |
| 10 | 0 | 6.85162E-03 | 5.94218E-04 | 0 |
| 11 | 1.002 | 8.32696E-03 | 6.31067E-04 | -4.05088E-05 |
| 12 | -4.931 | 0 | 0 | 0 |
| 13 | -3.651 | -2.91002E-03 | -8.23036E-05 | -3.97711E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.526 | mm | 0.0181 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 1.525 | mm | 0.0061 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.391 deg, position 1 | 2.9 | mm | 0.058 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 7.64 | mm | 0.0306 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 1.525 | mm | 0.0061 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 12.878 | mm | 0.0515 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 1.525 | mm | 0.00644 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
