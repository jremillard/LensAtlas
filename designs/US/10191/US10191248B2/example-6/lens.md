# Miniature camera lens, 7 elements, 7.05 mm, f/2.01

- lens: US10191248B2/example-6
- source: US10191248B2
- example: Example 6, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.05
- f_number: 2.01
- half_field_deg: 35.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 7 elements and
14 aspheric surfaces. The focal length is 7.05 mm at f/2.01, with a half field of 35.5 degrees.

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
| 1 | infinity | -0.543 | air | stop |
| 2 | 3.137 | 0.974 | 1.5438 / 55.57 | element 1, asphere |
| 3 | -304.981 | 0.025 | air | asphere |
| 4 | 4.311 | 0.333 | 1.6391 / 23.25 | element 2, asphere |
| 5 | 2.561 | 1.037 | air | asphere |
| 6 | 32.141 | 0.464 | 1.5348 / 55.66 | element 3, asphere |
| 7 | -56.524 | 0.025 | air | asphere |
| 8 | -312.099 | 0.938 | 1.5348 / 55.66 | element 4, asphere |
| 9 | 134.541 | 0.595 | air | asphere |
| 10 | 200 | 0.708 | 1.5348 / 55.66 | element 5, asphere |
| 11 | -3.532 | 0.025 | air | asphere |
| 12 | -16.516 | 1.218 | 1.6142 / 25.58 | element 6, asphere |
| 13 | 60.969 | 0.761 | air | asphere |
| 14 | -36.624 | 0.651 | 1.5348 / 55.66 | element 7, asphere |
| 15 | 3.386 | 0.34 | air | asphere |
| 16 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 17 | infinity | 0.601 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 1.961E-03 | -5.326E-04 | 3.341E-04 | -4.656E-05 | 0 | 0 | 0 |
| 3 | 0 | 4.675E-03 | 1.912E-03 | -8.674E-04 | 6.886E-05 | 0 | 0 | 0 |
| 4 | 0 | -2.514E-02 | 1.154E-02 | -3.234E-03 | 3.084E-04 | 0 | 0 | 0 |
| 5 | 0 | -3.275E-02 | 1.244E-02 | -3.247E-03 | 3.823E-04 | 0 | 0 | 0 |
| 6 | 0 | -5.063E-03 | -2.029E-03 | 2.071E-04 | -6.583E-05 | 0 | 0 | 0 |
| 7 | 0 | -3.506E-03 | -2.38E-03 | 1.621E-04 | -2.418E-05 | 0 | 0 | 0 |
| 8 | 0 | -6.421E-03 | -1.911E-04 | 4.698E-05 | 0 | 0 | 0 | 0 |
| 9 | 0 | -1.295E-02 | -4.765E-04 | -2.737E-05 | 0 | 0 | 0 | 0 |
| 10 | 0 | -1.118E-02 | 2.866E-03 | -9.384E-04 | 6.259E-05 | 0 | 0 | 0 |
| 11 | -3.168 | 1.642E-03 | 1.672E-03 | -6.246E-04 | 4.798E-05 | 0 | 0 | 0 |
| 12 | 0 | 5.036E-03 | -5.603E-04 | -9.471E-04 | 3.025E-04 | -4.211E-05 | 2.131E-06 | 0 |
| 13 | 0 | 5.811E-03 | -4.154E-03 | 8.805E-04 | -1.129E-04 | 8.777E-06 | -3.859E-07 | 7.448E-09 |
| 14 | 0 | -2.504E-02 | 9.899E-04 | 3.887E-04 | -5.23E-05 | 2.665E-06 | -5.665E-08 | 3.334E-10 |
| 15 | -5.344 | -2.118E-02 | 2.712E-03 | -2.426E-04 | 1.43E-05 | -4.662E-07 | 6.201E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.05 | mm | 0.0282 | printed | TABLE-US-00006 or the text next to it |
| ih | image height of the chief ray, magnitude | 35.5 deg | 5.06 | mm | 0.101 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
