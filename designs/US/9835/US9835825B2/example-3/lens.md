# Miniature camera lens, 6 elements, 4.59 mm, f/2.1

- lens: US9835825B2/example-3
- source: US9835825B2
- example: Example 3, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.59
- f_number: 2.1
- half_field_deg: 40.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 4.59 mm at f/2.1, with a half field of 40.3 degrees.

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
- Half field: 40.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.878 | 0.844 | 1.5346 / 56.1 | element 1, stop, asphere |
| 2 | 27.232 | 0.04 | air | asphere |
| 3 | -322.058 | 0.244 | 1.6355 / 23.9 | element 2, asphere |
| 4 | 4.026 | 0.196 | air | asphere |
| 5 | 3.848 | 0.496 | 1.5346 / 56.1 | element 3, asphere |
| 6 | 11.128 | 0.369 | air | asphere |
| 7 | -4.345 | 0.259 | 1.5346 / 56.1 | element 4, asphere |
| 8 | -4.706 | 0.343 | air | asphere |
| 9 | 3.96 | 0.942 | 1.6355 / 23.9 | element 5, asphere |
| 10 | 3.466 | 0.258 | air | asphere |
| 11 | 7.574 | 0.723 | 1.5346 / 56.1 | element 6, asphere |
| 12 | 3.354 | 0.15 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.503 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -5.636E-03 | 1.594E-02 | -2.429E-02 | 7.62E-03 | 4.343E-03 | -3.377E-03 | -2.417E-04 |
| 2 | 0 | 1.738E-01 | -5.001E-01 | 5.794E-01 | -3.653E-01 | 1.005E-01 | 3.971E-03 | -6.543E-03 |
| 3 | 0 | 1.64E-01 | -4.846E-01 | 6.087E-01 | -3.54E-01 | 5.146E-02 | 3.79E-02 | -1.371E-02 |
| 4 | 0 | 7.228E-03 | -9.529E-02 | 1.697E-01 | -8.571E-02 | -7.601E-03 | 2.148E-02 | -4.303E-03 |
| 5 | 0 | -4.083E-02 | -6.56E-02 | 7.09E-02 | -7.585E-02 | 5.002E-02 | -1.496E-02 | 3.489E-03 |
| 6 | 0 | -7.546E-03 | -1.3E-02 | -2.82E-02 | 1.626E-02 | -8.742E-04 | -1.791E-04 | 8.259E-04 |
| 7 | 0 | -2.078E-02 | 3.798E-02 | -2.367E-02 | 1.008E-03 | 1.391E-03 | 2.862E-03 | -1.263E-03 |
| 8 | 0 | -1.282E-01 | 1.159E-01 | -6.221E-02 | 2.267E-02 | 1.863E-04 | -2.416E-03 | 3.439E-04 |
| 9 | 0 | -1.47E-01 | 6.265E-02 | -3.562E-02 | 1.017E-02 | 6.489E-04 | -1.512E-03 | 2.946E-04 |
| 10 | 0 | -6.468E-02 | 4.669E-03 | 1.358E-04 | -1.441E-04 | 1.977E-05 | 3.982E-07 | -1.417E-07 |
| 11 | 0 | -8.232E-02 | 1.356E-02 | -1.084E-04 | -1.17E-04 | 1.489E-06 | 7.682E-07 | -2.89E-08 |
| 12 | 0 | -8.043E-02 | 1.531E-02 | -1.43E-03 | 1.383E-05 | 4.768E-06 | -3.487E-08 | -1.558E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.59 | mm | 0.0184 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
