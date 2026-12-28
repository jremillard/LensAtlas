# Miniature camera lens, 7 elements, 7.04 mm, f/1.83

- lens: US10191248B2/example-7
- source: US10191248B2
- example: Example 7, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.04
- f_number: 1.83
- half_field_deg: 35.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 7 elements and
14 aspheric surfaces. The focal length is 7.04 mm at f/1.83, with a half field of 35.5 degrees.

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
- Half field: 35.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.734 | air | stop |
| 2 | 3.085 | 1.19 | 1.5438 / 55.57 | element 1, asphere |
| 3 | 11.759 | 0.179 | air | asphere |
| 4 | 3.692 | 0.26 | 1.6391 / 23.25 | element 2, asphere |
| 5 | 2.891 | 0.468 | air | asphere |
| 6 | 26.089 | 0.756 | 1.5348 / 55.66 | element 3, asphere |
| 7 | -5.068 | 0.252 | air | asphere |
| 8 | -3.383 | 1.086 | 1.6391 / 23.25 | element 4, asphere |
| 9 | -6.318 | 0.242 | air | asphere |
| 10 | -4.06 | 0.638 | 1.5348 / 55.66 | element 5, asphere |
| 11 | -4.56 | 0.03 | air | asphere |
| 12 | 4.809 | 0.916 | 1.5348 / 55.66 | element 6, asphere |
| 13 | 16.148 | 0.975 | air | asphere |
| 14 | 100 | 0.883 | 1.5348 / 55.66 | element 7, asphere |
| 15 | 3.323 | 0.4 | air | asphere |
| 16 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 17 | infinity | 0.595 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 4.044E-03 | -3.141E-03 | 3.392E-03 | -1.779E-03 | 5.41E-04 | -8.553E-05 | 5.707E-06 |
| 3 | -14.45 | -4.974E-03 | -1.244E-03 | 8.003E-03 | -6.553E-03 | 2.649E-03 | -5.469E-04 | 4.528E-05 |
| 4 | -8.301 | -3.535E-02 | 2.668E-03 | 1.04E-02 | -1.003E-02 | 4.498E-03 | -1.043E-03 | 9.707E-05 |
| 5 | -6.359 | -2.547E-02 | 4.308E-03 | -5.864E-04 | -1.689E-04 | 7.675E-05 | -2.165E-05 | 2.37E-06 |
| 6 | 0 | -1.474E-02 | 3.464E-03 | -7.038E-03 | 4.593E-03 | -1.819E-03 | 4.294E-04 | -4.494E-05 |
| 7 | 3.978 | -7.569E-03 | -1.31E-03 | -1.548E-03 | 1.087E-03 | -2.984E-04 | 4.269E-05 | -2.475E-06 |
| 8 | -5.383 | -2.332E-02 | 7.453E-04 | -1.404E-03 | 8.168E-04 | -2.744E-04 | 4.76E-05 | -2.467E-06 |
| 9 | 0 | -5.307E-03 | 3.277E-04 | -6.69E-05 | -2.278E-06 | 3.451E-06 | 6.729E-07 | 0 |
| 10 | 0 | 6.152E-03 | 1.575E-04 | 2.602E-05 | 9.558E-07 | 9.317E-07 | 3.936E-07 | -7.412E-08 |
| 11 | -1.606 | -1.201E-02 | 2.232E-03 | 3.14E-04 | -1.011E-04 | 8.609E-06 | 1.316E-07 | -4.845E-08 |
| 12 | -16.59 | 1.017E-02 | -9.959E-03 | 2.712E-03 | -4.412E-04 | 3.639E-05 | -1.248E-06 | 7.864E-09 |
| 13 | 0 | 2.185E-02 | -1.282E-02 | 2.998E-03 | -4.338E-04 | 3.706E-05 | -1.702E-06 | 3.236E-08 |
| 14 | 0 | -2.464E-02 | 1.071E-03 | 2.646E-04 | -3.718E-05 | 1.93E-06 | -3.74E-08 | 0 |
| 15 | -0.6122 | -3.437E-02 | 4.544E-03 | -5.099E-04 | 4.068E-05 | -2.029E-06 | 5.488E-08 | -6.111E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.04 | mm | 0.0282 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 35.5 deg | 5.06 | mm | 0.101 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
