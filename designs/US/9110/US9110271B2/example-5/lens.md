# Miniature camera lens, 7 elements, 6.878 mm, f/2.4

- lens: US9110271B2/example-5
- source: US9110271B2
- example: Example 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.878
- f_number: 2.4
- half_field_deg: 40.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 7 elements and
14 aspheric surfaces. The focal length is 6.878 mm at f/2.4, with a half field of 40.7 degrees.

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
- Half field: 40.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.15 | air | stop |
| 2 | 4.675 | 0.859 | 1.5438 / 55.57 | element 1, asphere |
| 3 | -8.414 | 0.062 | air | asphere |
| 4 | -200 | 0.45 | 1.6349 / 23.97 | element 2, asphere |
| 5 | 7.659 | 0.786 | air | asphere |
| 6 | -21.168 | 0.691 | 1.5438 / 55.57 | element 3, asphere |
| 7 | -7.732 | 0.05 | air | asphere |
| 8 | 21.372 | 0.6 | 1.6349 / 23.97 | element 4, asphere |
| 9 | 9.658 | 0.49 | air | asphere |
| 10 | -3.936 | 1.255 | 1.5346 / 56.16 | element 5, asphere |
| 11 | -1.916 | 0.053 | air | asphere |
| 12 | 10.446 | 0.7 | 1.6349 / 23.97 | element 6, asphere |
| 13 | 4.872 | 0.62 | air | asphere |
| 14 | 5.8439 | 1.076 | 1.5346 / 56.16 | element 7, asphere |
| 15 | 2.3606 | 0.8 | air | asphere |
| 16 | infinity | 0.3 | 1.564 / 51.3 |  |
| 17 | infinity | 0.825 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -2.432E-03 | -2.089E-03 | 7.323E-04 | -3.283E-04 | 0 | 0 | 0 |
| 3 | 0 | 4.564E-03 | -2.681E-04 | -1.27E-03 | -5.908E-05 | 0 | 0 | 0 |
| 4 | 0 | -8.319E-03 | 5.956E-03 | -2.557E-03 | 1.074E-04 | 0 | 0 | 0 |
| 5 | 0 | -2.155E-02 | 5.035E-03 | -1.393E-03 | 1.608E-05 | 0 | 0 | 0 |
| 6 | 0 | -7.998E-03 | -2.37E-03 | 6.397E-05 | 0 | 0 | 0 | 0 |
| 7 | 0 | 2.52E-03 | -2.179E-03 | -1.145E-04 | 0 | 0 | 0 | 0 |
| 8 | 0 | -1.669E-02 | 3.46E-04 | -3.424E-04 | 1.356E-05 | 0 | 0 | 0 |
| 9 | 0 | -1.691E-02 | 9.317E-04 | -1.628E-04 | 2.288E-05 | 0 | 0 | 0 |
| 10 | 0 | 1.727E-03 | 1.965E-03 | -4.42E-05 | -8.083E-06 | 0 | 0 | 0 |
| 11 | -2.666 | -1.334E-02 | 1.895E-03 | 1.214E-04 | -1.279E-05 | -7.944E-07 | 7.298E-08 | 0 |
| 12 | 0 | -3.078E-04 | -5.628E-04 | 1.934E-05 | -2.787E-06 | 1.451E-07 | 0 | 0 |
| 13 | 0 | -6.574E-03 | -9.109E-05 | 5.202E-06 | -2.477E-07 | 2.263E-08 | -7.679E-10 | 0 |
| 14 | 0 | -1.543E-02 | 5.717E-04 | 7.067E-06 | -9.246E-07 | 1.347E-08 | 2.033E-10 | -4.363E-12 |
| 15 | -4.955 | -8.384E-03 | 4.834E-04 | -2.101E-05 | 4.973E-07 | -7.305E-09 | 8.752E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.878 | mm | 0.0275 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.7 deg | 5.99 | mm | 0.12 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
