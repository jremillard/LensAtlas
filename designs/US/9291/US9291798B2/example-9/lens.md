# Miniature camera lens, 6 elements, 6.909 mm, f/2.41

- lens: US9291798B2/example-9
- source: US9291798B2
- example: Example 9, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.909
- f_number: 2.41
- half_field_deg: 41
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 6.909 mm at f/2.41, with a half field of 41 degrees.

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
- Half field: 41.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.23 | air | stop |
| 2 | 3.4 | 1.281 | 1.5438 / 55.57 | element 1, asphere |
| 3 | -10.751 | 0.114 | air | asphere |
| 4 | 32.75 | 0.45 | 1.6349 / 23.97 | element 2, asphere |
| 5 | 4.09 | 0.501 | air | asphere |
| 6 | 10.92 | 0.716 | 1.5346 / 56.16 | element 3, asphere |
| 7 | -105.924 | 0.501 | air | asphere |
| 8 | -3.044 | 1.083 | 1.5346 / 56.16 | element 4, asphere |
| 9 | -2.194 | 0.053 | air | asphere |
| 10 | 7.154 | 0.769 | 1.6142 / 25.58 | element 5, asphere |
| 11 | 7.331 | 0.731 | air | asphere |
| 12 | -21.18 | 1 | 1.5346 / 56.16 | element 6, asphere |
| 13 | 3.815 | 0.7 | air | asphere |
| 14 | infinity | 0.3 | 1.564 / 51.3 |  |
| 15 | infinity | 0.603 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -2.054E-03 | -1.032E-03 | 1.635E-04 | -1.975E-04 | 0 | 0 | 0 |
| 3 | 0 | 7.097E-03 | -6.396E-03 | -5.385E-04 | 2.329E-04 | 0 | 0 | 0 |
| 4 | 0 | 1.854E-03 | -3.369E-04 | -2.67E-03 | 6.838E-04 | 0 | 0 | 0 |
| 5 | 0 | -9.973E-03 | 6.64E-03 | -2.29E-03 | 3.7E-04 | 0 | 0 | 0 |
| 6 | 0 | -1.741E-02 | 1.031E-03 | -3.293E-04 | 1.826E-04 | 0 | 0 | 0 |
| 7 | 0 | -7.205E-03 | -2.31E-04 | -1.787E-04 | 1.002E-04 | 0 | 0 | 0 |
| 8 | 0 | 1.689E-02 | 1.595E-03 | 2.109E-05 | -2.603E-05 | 0 | 0 | 0 |
| 9 | -2.488 | -8.823E-03 | 2.685E-03 | 9.872E-05 | -2.21E-05 | -1.308E-06 | 8.363E-08 | 0 |
| 10 | 0 | -1.043E-02 | 3.311E-04 | -4.17E-05 | -5.012E-06 | 4.209E-07 | 0 | 0 |
| 11 | 0 | -6.524E-03 | -2.498E-04 | 1.449E-05 | -5.031E-07 | -5.571E-10 | 1.274E-09 | 0 |
| 12 | 0 | -9.314E-03 | 5.346E-04 | 6.335E-06 | -9.193E-07 | 1.189E-08 | 1.7E-10 | -1.078E-12 |
| 13 | -10 | -8.578E-03 | 5.101E-04 | -2.015E-05 | 4.062E-07 | -7.831E-09 | 1.639E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.909 | mm | 0.0276 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.0 deg | 5.992 | mm | 0.12 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
