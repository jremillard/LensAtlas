# Miniature camera lens, 5 elements, 4.565 mm, f/2.04

- lens: US9417432B2/example-5
- source: US9417432B2
- example: Example 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.565
- f_number: 2.04
- half_field_deg: 38.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 5 elements and
10 aspheric surfaces. The focal length is 4.565 mm at f/2.04, with a half field of 38.9 degrees.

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
- Half field: 38.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.35 | air | stop |
| 2 | 1.97 | 0.652 | 1.5438 / 55.57 | element 1, asphere |
| 3 | 56.036 | 0.075 | air | asphere |
| 4 | 5.685 | 0.226 | 1.6349 / 23.97 | element 2, asphere |
| 5 | 2.253 | 0.532 | air | asphere |
| 6 | 18.792 | 0.661 | 1.5346 / 56.16 | element 3, asphere |
| 7 | -14.836 | 0.659 | air | asphere |
| 8 | -28.478 | 0.6 | 1.5348 / 55.66 | element 4, asphere |
| 9 | -1.786 | 0.475 | air | asphere |
| 10 | -10.487 | 0.5 | 1.5348 / 55.66 | element 5, asphere |
| 11 | 1.618 | 0.32 | air | asphere |
| 12 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.645 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 4.418E-03 | 7.098E-03 | -1.519E-02 | 1.917E-02 | -7.374E-03 | 0 | 0 |
| 3 | 0 | -4.897E-02 | 1.12E-01 | -8.796E-02 | 2.813E-02 | -5.751E-03 | 0 | 0 |
| 4 | 0 | -1.488E-01 | 2.31E-01 | -1.691E-01 | 3.8E-02 | 1.079E-03 | 0 | 0 |
| 5 | 0 | -1.11E-01 | 1.666E-01 | -1.115E-01 | 2.672E-02 | 3.291E-03 | 0 | 0 |
| 6 | 0 | -5.385E-02 | 1.12E-02 | -2.6E-03 | 1.08E-03 | 9.289E-04 | 0 | 0 |
| 7 | 0 | -3.392E-02 | -3.502E-02 | 3.196E-02 | -1.542E-02 | 3.435E-03 | 0 | 0 |
| 8 | 0 | 4.702E-02 | -4.147E-02 | 1.321E-02 | -2.995E-03 | 3.092E-04 | 0 | 0 |
| 9 | -3.674 | 7.337E-02 | -4.872E-02 | 1.523E-02 | -2.177E-03 | 1.177E-04 | -4.407E-07 | 0 |
| 10 | 0 | -5.134E-02 | -1.838E-02 | 1.603E-02 | -3.9E-03 | 4.635E-04 | -2.775E-05 | 6.702E-07 |
| 11 | -6.142 | -5.661E-02 | 1.58E-02 | -3.294E-03 | 4.797E-04 | -4.867E-05 | 2.993E-06 | -7.898E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.565 | mm | 0.0183 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.9 deg | 3.744 | mm | 0.0749 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
