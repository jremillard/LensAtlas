# Miniature camera lens, 5 elements, 3.27 mm, f/2.6

- lens: US9134506B2/example-1
- source: US9134506B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.27
- f_number: 2.6
- half_field_deg: 42.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 5 elements and
10 aspheric surfaces. The focal length is 3.27 mm at f/2.6, with a half field of 42.2 degrees.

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
- Half field: 42.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.14 | air | stop |
| 2 | 1.238 | 0.44 | 1.544 / 55.6 | element 1, asphere |
| 3 | -7.636 | 0.03 | air | asphere |
| 4 | -6.63 | 0.25 | 1.638 / 23.3 | element 2, asphere |
| 5 | 3.665 | 0.21 | air | asphere |
| 6 | 6.102 | 0.333 | 1.535 / 56.1 | element 3, asphere |
| 7 | 5.346 | 0.267 | air | asphere |
| 8 | -1.607 | 0.347 | 1.544 / 55.6 | element 4, asphere |
| 9 | -0.772 | 0.421 | air | asphere |
| 10 | -3.843 | 0.25 | 1.525 / 56 | element 5, asphere |
| 11 | 1.246 | 0.2 | air | asphere |
| 12 | infinity | 0.1 | 1.517 / 64.2 |  |
| 13 | infinity | 0.7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.18 | 1.485E-03 | -1.757E-01 | -2.386E-01 | -3.473E-01 | 0 | 0 | 0 |
| 3 | 0 | -4.595E-02 | -4.501E-02 | -5.98E-02 | -1.528E+00 | 2.039E+00 | 0 | 0 |
| 4 | 0 | 2.775E-01 | 4.381E-01 | -2.765E-01 | -1.364E+00 | 2.539E+00 | 0 | 0 |
| 5 | 0 | 2.719E-01 | 3.789E-01 | -2.34E-01 | 6.182E-01 | 1.806E+00 | -4.048E+00 | 0 |
| 6 | 0 | -3.949E-01 | 1.686E-01 | 1.194E-01 | -4.405E-01 | 1.206E-01 | 1.01E+00 | 1.062E+00 |
| 7 | 7.681 | -1.857E-01 | -1.747E-01 | 2.614E-02 | -1.002E-01 | 8.639E-02 | 8.939E-02 | -6.472E-02 |
| 8 | -18.25 | 1.212E-01 | -1.689E-01 | -1.225E-01 | 9.822E-03 | -4.558E-02 | 2.101E-02 | 0 |
| 9 | -3.759 | 9.767E-03 | 1.593E-01 | -1.787E-01 | 8.441E-02 | -1.275E-02 | -1.146E-03 | 0 |
| 10 | 0 | -2.135E-01 | 7.426E-02 | 5.393E-04 | 1.646E-04 | -3.436E-04 | -1.043E-04 | 0 |
| 11 | -15.15 | -1.918E-01 | 9.146E-02 | -2.977E-02 | 4.657E-03 | -3.577E-04 | 2.641E-05 | -1.253E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.27 | mm | 0.0131 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 42.2 deg | 2.96 | mm | 0.0592 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
