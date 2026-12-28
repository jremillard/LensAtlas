# Miniature camera lens, 7 elements, 7.47 mm, f/2.6

- lens: US9507125B2/example-9
- source: US9507125B2
- example: Example 9, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.47
- f_number: 2.6
- half_field_deg: 38.23
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 7 elements and
14 aspheric surfaces. The focal length is 7.47 mm at f/2.6, with a half field of 38.23 degrees.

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
- Half field: 38.23 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.789 | 0.46 | 1.5438 / 55.57 | element 1, asphere |
| 2 | 16.752 | 0.16 | air | asphere |
| 3 | infinity | 0.11 | air | stop |
| 4 | 95 | 0.52 | 1.5438 / 55.57 | element 2, asphere |
| 5 | -7.479 | 0.018 | air | asphere |
| 6 | 5.133 | 0.5 | 1.6349 / 23.97 | element 3, asphere |
| 7 | 2.77 | 0.451 | air | asphere |
| 8 | 26.898 | 0.725 | 1.5438 / 55.57 | element 4, asphere |
| 9 | -5.144 | 0.783 | air | asphere |
| 10 | -2.2 | 1.444 | 1.5438 / 55.57 | element 5, asphere |
| 11 | -2.832 | 0.02 | air | asphere |
| 12 | 4.504 | 1.293 | 1.5438 / 55.57 | element 6, asphere |
| 13 | 4.2233 | 1.299 | air | asphere |
| 14 | -11.9795 | 0.927 | 1.6142 / 25.58 | element 7, asphere |
| 15 | 13.4543 | 0.25 | air | asphere |
| 16 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 17 | infinity | 0.687 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -8.273E-03 | -2.605E-03 | 0 | 0 | 0 | 0 | 0 |
| 2 | 0 | -9.963E-03 | -2.187E-04 | 0 | 0 | 0 | 0 | 0 |
| 4 | 0 | 5.816E-03 | -8.235E-04 | 0 | 0 | 0 | 0 | 0 |
| 5 | 0 | 3.443E-03 | -2.066E-03 | -1.004E-03 | 3.321E-04 | 0 | 0 | 0 |
| 6 | -27.83 | -1.061E-02 | -2.861E-04 | -8.302E-05 | 1.942E-04 | 0 | 0 | 0 |
| 7 | -7.256 | -3.471E-03 | 8.096E-04 | 2.716E-04 | -1.35E-04 | 2.58E-05 | 0 | 0 |
| 8 | 0 | -5.906E-03 | 1.742E-03 | 0 | 0 | 0 | 0 | 0 |
| 9 | 0 | -9.927E-04 | 1.172E-03 | 0 | 0 | 0 | 0 | 0 |
| 10 | 0 | 2.847E-02 | -1.587E-03 | 0 | 0 | 0 | 0 | 0 |
| 11 | -0.9979 | -1.491E-03 | 3.939E-04 | -2.078E-04 | 0 | 0 | 0 | 0 |
| 12 | 0 | -2.009E-02 | 8.868E-04 | -1.527E-04 | 0 | 0 | 0 | 0 |
| 13 | 0 | -1.31E-02 | 2.096E-04 | -1.462E-05 | 0 | 0 | 0 | 0 |
| 14 | 0 | -8.896E-03 | 3.261E-04 | 0 | 0 | 0 | 0 | 0 |
| 15 | 0 | -9.55E-03 | 2.211E-04 | 4.801E-06 | -1.574E-07 | -2.691E-09 | 9.923E-11 | -1.248E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.47 | mm | 0.0299 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.23 deg | 5.99 | mm | 0.12 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
