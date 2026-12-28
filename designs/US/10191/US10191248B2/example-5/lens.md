# Miniature camera lens, 7 elements, 7.07 mm, f/2.08

- lens: US10191248B2/example-5
- source: US10191248B2
- example: Example 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.07
- f_number: 2.08
- half_field_deg: 35.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 7 elements and
14 aspheric surfaces. The focal length is 7.07 mm at f/2.08, with a half field of 35.5 degrees.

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
| 1 | infinity | -0.763 | air | stop |
| 2 | 3.124 | 1.196 | 1.5438 / 55.57 | element 1, asphere |
| 3 | 22.29 | 0.342 | air | asphere |
| 4 | -6.797 | 0.26 | 1.6391 / 23.25 | element 2, asphere |
| 5 | -100 | 0.389 | air | asphere |
| 6 | 4.544 | 0.282 | 1.5348 / 55.66 | element 3, asphere |
| 7 | 5.738 | 0.361 | air | asphere |
| 8 | 9.604 | 0.713 | 1.5348 / 55.66 | element 4, asphere |
| 9 | 21.488 | 0.766 | air | asphere |
| 10 | -8.892 | 0.672 | 1.5438 / 55.57 | element 5, asphere |
| 11 | -3.007 | 0.03 | air | asphere |
| 12 | -31.825 | 1.15 | 1.6142 / 25.58 | element 6, asphere |
| 13 | 39.416 | 0.843 | air | asphere |
| 14 | -100 | 0.651 | 1.5348 / 55.66 | element 7, asphere |
| 15 | 3.196 | 0.34 | air | asphere |
| 16 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 17 | infinity | 0.608 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 6.774E-04 | -2.737E-04 | 2.628E-04 | -7.102E-05 | 0 | 0 | 0 |
| 3 | 0 | 2.353E-03 | -6.591E-04 | -4.045E-04 | -5.296E-05 | 0 | 0 | 0 |
| 4 | 0 | 3.31E-02 | -1.296E-02 | 2.525E-03 | -2.68E-04 | 0 | 0 | 0 |
| 5 | 0 | 2.99E-02 | -1.204E-02 | 2.946E-03 | -2.065E-04 | 0 | 0 | 0 |
| 6 | 0 | -7.78E-03 | -3.417E-03 | 1.118E-04 | 7.835E-05 | 0 | 0 | 0 |
| 7 | 0 | -4.218E-03 | -3.03E-03 | 1.352E-04 | 7.224E-05 | 0 | 0 | 0 |
| 8 | 0 | -1.063E-02 | -2.298E-04 | 4.425E-05 | 0 | 0 | 0 | 0 |
| 9 | 0 | -1.09E-02 | -3.063E-04 | -1.676E-04 | 0 | 0 | 0 | 0 |
| 10 | 0 | -7.975E-03 | 3.573E-03 | -1.026E-03 | 5.987E-05 | 0 | 0 | 0 |
| 11 | -2.027 | 6.022E-04 | 1.601E-03 | -6.439E-04 | 5.865E-05 | 0 | 0 | 0 |
| 12 | 0 | 1.995E-03 | -5.653E-04 | -9.592E-04 | 3.05E-04 | -4.153E-05 | 2.095E-06 | 0 |
| 13 | 0 | 2.804E-03 | -4.002E-03 | 8.779E-04 | -1.135E-04 | 8.707E-06 | -3.764E-07 | 7.374E-09 |
| 14 | 0 | -2.777E-02 | 8.375E-04 | 3.958E-04 | -5.174E-05 | 2.678E-06 | -5.554E-08 | 1.926E-10 |
| 15 | -6.107 | -2.042E-02 | 2.641E-03 | -2.41E-04 | 1.421E-05 | -4.664E-07 | 6.392E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.07 | mm | 0.0283 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 35.5 deg | 5.06 | mm | 0.101 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
