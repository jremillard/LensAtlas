# Miniature camera lens, 7 elements, 7.35 mm, f/2.5

- lens: US9507125B2/example-8
- source: US9507125B2
- example: Example 8, TABLE-US-00008 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.35
- f_number: 2.5
- half_field_deg: 38.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 7 elements and
14 aspheric surfaces. The focal length is 7.35 mm at f/2.5, with a half field of 38.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.126 | 0.488 | 1.5438 / 55.57 | element 1, asphere |
| 2 | 27.823 | 0.176 | air | asphere |
| 3 | infinity | 0.128 | air | stop |
| 4 | -9.107 | 0.504 | 1.5438 / 55.57 | element 2, asphere |
| 5 | -5.481 | 0.018 | air | asphere |
| 6 | 4.477 | 0.377 | 1.6349 / 23.97 | element 3, asphere |
| 7 | 2.596 | 0.255 | air | asphere |
| 8 | 5.706 | 0.494 | 1.5438 / 55.57 | element 4, asphere |
| 9 | 95 | 1.192 | air | asphere |
| 10 | -2.34 | 1.176 | 1.5438 / 55.57 | element 5, asphere |
| 11 | -2.194 | 0.018 | air | asphere |
| 12 | 6.759 | 1.6 | 1.5438 / 55.57 | element 6, asphere |
| 13 | 4.7209 | 1.036 | air | asphere |
| 14 | -7.3276 | 0.926 | 1.6142 / 25.58 | element 7, asphere |
| 15 | 69.3383 | 0.3 | air | asphere |
| 16 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 17 | infinity | 0.639 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -8.517E-03 | -2.536E-03 | -3.671E-04 | 0 | 0 | 0 | 0 |
| 2 | 0 | -9.012E-03 | 1.39E-03 | 0 | 0 | 0 | 0 | 0 |
| 4 | 0 | 1.127E-02 | 1.686E-03 | 0 | 0 | 0 | 0 | 0 |
| 5 | 0 | 4.298E-03 | -1.531E-03 | -1.432E-03 | 3.826E-04 | 0 | 0 | 0 |
| 6 | -26.32 | -1.117E-02 | -6.914E-04 | -3.742E-05 | 1.584E-04 | 0 | 0 | 0 |
| 7 | -7.472 | -3.998E-03 | 1.248E-03 | 3.045E-04 | -1.142E-04 | 2.381E-05 | -7.263E-07 | 0 |
| 8 | 0 | -3.26E-03 | 7.717E-04 | 0 | 0 | 0 | 0 | 0 |
| 9 | 0 | 5.63E-03 | 5.377E-04 | 0 | 0 | 0 | 0 | 0 |
| 10 | 0 | 1.646E-02 | -2.033E-03 | 4.884E-04 | 0 | 0 | 0 | 0 |
| 11 | -0.7896 | -2.76E-03 | 4.905E-04 | -1.012E-04 | 0 | 0 | 0 | 0 |
| 12 | 0 | -1.839E-02 | 9.492E-04 | -8.811E-05 | 0 | 0 | 0 | 0 |
| 13 | 0 | -1.264E-02 | 5.286E-04 | -2.519E-05 | 2.486E-07 | 0 | 0 | 0 |
| 14 | 0 | 4.685E-04 | -1.829E-06 | 0 | 0 | 0 | 0 | 0 |
| 15 | 0 | -5.386E-03 | 1.687E-04 | -2.906E-07 | -9.285E-09 | -1.847E-09 | 1.26E-12 | 2.94E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.35 | mm | 0.0294 | printed | TABLE-US-00008 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.1 deg | 5.99 | mm | 0.12 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `ih` (calculated 5.81987): the printed half field 38.1 deg gives 5.82 by
  calculation; the patent prints ih=5.99 (the common sensor half diagonal) in every example.
