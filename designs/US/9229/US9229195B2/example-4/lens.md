# Miniature camera lens, 5 elements, 2.87 mm, f/2.46

- lens: US9229195B2/example-4
- source: US9229195B2
- example: Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.87
- f_number: 2.46
- half_field_deg: 44.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 5 elements and
10 aspheric surfaces. The focal length is 2.87 mm at f/2.46, with a half field of 44.7 degrees.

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
- Half field: 44.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.02 | air | stop |
| 2 | 9.5 | 0.767 | 1.544 / 55.57 | element 1, asphere |
| 3 | -1.268 | 0.055 | air | asphere |
| 4 | 4.464 | 0.27 | 1.635 / 23.91 | element 2, asphere |
| 5 | 1.543 | 0.538 | air | asphere |
| 6 | -1.417 | 0.607 | 1.544 / 55.57 | element 3, asphere |
| 7 | -0.953 | 0.032 | air | asphere |
| 8 | 2.073 | 0.271 | 1.535 / 56.16 | element 4, asphere |
| 9 | 2.243 | 0.169 | air | asphere |
| 10 | 3.638 | 0.41 | 1.535 / 56.16 | element 5, asphere |
| 11 | 1.291 | 0.337 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.635 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -6.109E-02 | -5.878E-01 | 1.517E+00 | -1.817E+00 | 0 | 0 | 0 |
| 3 | -10.22 | -4.793E-01 | 7.284E-01 | -1.384E+00 | 1.902E+00 | -1.174E+00 | 0 | 0 |
| 4 | 0 | -1.186E-01 | -7.674E-02 | 3.369E-01 | -1.941E-01 | 0 | 0 | 0 |
| 5 | -6.2 | -3.728E-02 | 6.93E-02 | -9.313E-02 | 1.192E-01 | -6.097E-02 | 0 | 0 |
| 6 | 0.1846 | 1.606E-01 | -1.076E-01 | 4.239E-01 | -1.92E-01 | -2.061E-01 | 2.243E-01 | -6.194E-02 |
| 7 | -5.462 | -5.923E-01 | 9.89E-01 | -1.271E+00 | 1.186E+00 | -5.6E-01 | 1.008E-01 | 0 |
| 8 | -1.182 | -2.542E-01 | 1.208E-01 | -2.459E-02 | 0 | 0 | 0 | 0 |
| 9 | 0 | -1.446E-01 | 4.357E-02 | -7.494E-03 | 0 | 0 | 0 | 0 |
| 10 | 0 | -6.492E-02 | 3.083E-03 | 0 | 0 | 0 | 0 | 0 |
| 11 | -3.416 | -1.311E-01 | 7.851E-02 | -4.457E-02 | 1.779E-02 | -4.425E-03 | 5.945E-04 | -3.267E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.87 | mm | 0.0115 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 44.7 deg | 2.85 | mm | 0.057 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
