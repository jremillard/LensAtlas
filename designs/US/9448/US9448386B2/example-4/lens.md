# Miniature camera lens, 7 elements, 7.6 mm, f/1.8

- lens: US9448386B2/example-4
- source: US9448386B2
- example: Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.6
- f_number: 1.8
- half_field_deg: 38.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 7 elements and
14 aspheric surfaces. The focal length is 7.6 mm at f/1.8, with a half field of 38.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.529 | 1.317 | 1.5346 / 56.1 | element 1, asphere |
| 2 | 33.438 | 0.049 | air | stop, asphere |
| 3 | 7.726 | 0.342 | 1.6355 / 24 | element 2, asphere |
| 4 | 4.706 | 0.102 | air | asphere |
| 5 | 7.886 | 0.619 | 1.5346 / 56.1 | element 3, asphere |
| 6 | 34.516 | 0.927 | air | asphere |
| 7 | -3.697 | 0.503 | 1.6355 / 24 | element 4, asphere |
| 8 | -4.776 | 0.05 | air | asphere |
| 9 | 48.982 | 1.083 | 1.6355 / 24 | element 5, asphere |
| 10 | 24.422 | 0.297 | air | asphere |
| 11 | 4.582 | 1.054 | 1.5346 / 56.1 | element 6, asphere |
| 12 | 5.774 | 0.608 | air | asphere |
| 13 | 7.279 | 1.416 | 1.6355 / 24 | element 7, asphere |
| 14 | 3.697 | 0.44 | air | asphere |
| 15 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 16 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -2.152E-03 | 1.571E-04 | -1.329E-04 | -2.775E-06 | -6.955E-07 | -9.756E-08 | 2.094E-08 |
| 2 | 0 | 1.297E-02 | -1.458E-02 | 5.172E-03 | -9.133E-04 | 5.234E-05 | 5.794E-06 | -7.303E-07 |
| 3 | 0 | 1.428E-02 | -2.06E-02 | 7.409E-03 | -1.297E-03 | 9.705E-05 | 1.548E-06 | -5.924E-07 |
| 4 | 0 | 5.601E-03 | -1.275E-02 | 3.424E-03 | -3.521E-04 | 1.209E-06 | -5.725E-07 | 1.186E-07 |
| 5 | 0 | 6.052E-03 | -3.836E-03 | 1.352E-03 | -1.24E-04 | -5.95E-07 | 9.22E-07 | -5.702E-08 |
| 6 | 0 | -3.13E-03 | 6.224E-04 | 9.555E-04 | -3.405E-04 | 2.696E-05 | 5.073E-06 | -9.22E-07 |
| 7 | 0 | -1.157E-02 | 1.845E-03 | -2.713E-06 | -2.778E-05 | -1.401E-05 | 1.382E-06 | 2.677E-07 |
| 8 | 0 | -1.124E-02 | 2.411E-03 | 9.544E-06 | 5.236E-06 | -1.552E-06 | -1.909E-06 | 6.714E-07 |
| 9 | 0 | -4.523E-03 | -5.47E-04 | 2.81E-05 | -1.175E-05 | -7.069E-07 | 8.915E-08 | -1.659E-08 |
| 10 | 0 | -5.602E-03 | -1.464E-04 | 5.674E-05 | -4.007E-06 | 2.015E-07 | -1.075E-09 | -8.115E-10 |
| 11 | 0 | -1.161E-02 | 3.886E-05 | 3.992E-06 | 5.577E-07 | -4.023E-09 | 4.113E-10 | -9.561E-10 |
| 12 | 0 | -5.729E-03 | -3.82E-04 | 3.626E-05 | -1.64E-06 | 3.512E-08 | 8.914E-11 | -1.691E-11 |
| 13 | 0 | -2.061E-02 | 1.38E-03 | -3.293E-05 | -1.823E-08 | 5.235E-09 | 1.298E-11 | 2.274E-12 |
| 14 | -7.048 | -8.102E-03 | 4.452E-04 | -1.654E-05 | 3.003E-07 | 1.157E-08 | -6.759E-10 | 8.719E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.6 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
