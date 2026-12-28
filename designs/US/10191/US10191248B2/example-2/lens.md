# Miniature camera lens, 7 elements, 7.24 mm, f/1.78

- lens: US10191248B2/example-2
- source: US10191248B2
- example: Example 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.24
- f_number: 1.78
- half_field_deg: 35
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 7 elements and
14 aspheric surfaces. The focal length is 7.24 mm at f/1.78, with a half field of 35 degrees.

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
- Half field: 35.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.737 | air | stop |
| 2 | 3.194 | 1.306 | 1.5438 / 55.57 | element 1, asphere |
| 3 | -99 | 0.025 | air | asphere |
| 4 | 4.434 | 0.336 | 1.6391 / 23.25 | element 2, asphere |
| 5 | 2.572 | 0.899 | air | asphere |
| 6 | 61.967 | 0.537 | 1.5348 / 55.66 | element 3, asphere |
| 7 | -18.462 | 0.025 | air | asphere |
| 8 | 99 | 0.643 | 1.5348 / 55.66 | element 4, asphere |
| 9 | 84 | 0.709 | air | asphere |
| 10 | -12.706 | 0.59 | 1.5348 / 55.66 | element 5, asphere |
| 11 | -3.032 | 0.025 | air | asphere |
| 12 | -11.488 | 1.497 | 1.6142 / 25.58 | element 6, asphere |
| 13 | -44.493 | 0.417 | air | asphere |
| 14 | -99 | 0.78 | 1.5348 / 55.66 | element 7, asphere |
| 15 | 3.131 | 0.34 | air | asphere |
| 16 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 17 | infinity | 0.713 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 1.211E-03 | -6.238E-04 | 2.808E-04 | -3.399E-05 | 0 | 0 | 0 |
| 3 | 0 | 4.682E-03 | 1.88E-03 | -8.34E-04 | 6.919E-05 | 0 | 0 | 0 |
| 4 | 0 | -2.511E-02 | 1.163E-02 | -3.26E-03 | 3.051E-04 | 0 | 0 | 0 |
| 5 | 0 | -3.283E-02 | 1.227E-02 | -3.279E-03 | 3.588E-04 | 0 | 0 | 0 |
| 6 | 0 | -3.311E-03 | -2.017E-03 | 2.197E-04 | -6.487E-05 | 0 | 0 | 0 |
| 7 | 0 | -2.853E-03 | -2.357E-03 | 1.569E-04 | -2.318E-05 | 0 | 0 | 0 |
| 8 | 0 | -6.946E-03 | -9.364E-05 | 5.12E-05 | 0 | 0 | 0 | 0 |
| 9 | 0 | -9.118E-03 | -6.852E-04 | -4.378E-05 | 0 | 0 | 0 | 0 |
| 10 | 0 | -6.338E-03 | 3.004E-03 | -9.952E-04 | 6.164E-05 | 0 | 0 | 0 |
| 11 | -3.1 | 1.866E-03 | 1.891E-03 | -6.108E-04 | 4.524E-05 | 0 | 0 | 0 |
| 12 | 0 | 6.205E-03 | -5.199E-04 | -9.594E-04 | 3.024E-04 | -4.213E-05 | 2.16E-06 | 0 |
| 13 | 0 | 6.366E-03 | -4.132E-03 | 8.854E-04 | -1.129E-04 | 8.766E-06 | -3.874E-07 | 7.45E-09 |
| 14 | 0 | -2.394E-02 | 9.367E-04 | 3.871E-04 | -5.232E-05 | 2.667E-06 | -5.647E-08 | 3.325E-10 |
| 15 | -6.544 | -1.926E-02 | 2.621E-03 | -2.44E-04 | 1.436E-05 | -4.627E-07 | 6.113E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.24 | mm | 0.029 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 35.0 deg | 5.06 | mm | 0.101 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
