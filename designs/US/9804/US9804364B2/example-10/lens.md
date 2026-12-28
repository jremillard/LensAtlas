# Miniature camera lens, 6 elements, 6.788 mm, f/2.41

- lens: US9804364B2/example-10
- source: US9804364B2
- example: Example 10, TABLE-US-00010 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.788
- f_number: 2.41
- half_field_deg: 41.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Image pickup lens". It has 6 elements
and 12 aspheric surfaces. The focal length is 6.788 mm at f/2.41, with a half field of 41.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.99 | 0.48 | 1.5438 / 55.57 | element 1, asphere |
| 2 | 12.703 | 0.382 | air | asphere |
| 3 | 3.883 | 1.061 | 1.5438 / 55.57 | element 2, asphere |
| 4 | -5.988 | -0.098 | air | asphere |
| 5 | infinity | 0.182 | air | stop |
| 6 | 6.184 | 0.48 | 1.6349 / 23.97 | element 3, asphere |
| 7 | 2.54 | 0.967 | air | asphere |
| 8 | 6.865 | 0.603 | 1.5346 / 56.16 | element 4, asphere |
| 9 | 6.751 | 0.614 | air | asphere |
| 10 | -11.813 | 1.404 | 1.5346 / 56.16 | element 5, asphere |
| 11 | -1.934 | 0.514 | air | asphere |
| 12 | 200 | 0.99 | 1.5346 / 56.16 | element 6, asphere |
| 13 | 2.082 | 0.7 | air | asphere |
| 14 | infinity | 0.3 | 1.567 / 37.8 |  |
| 15 | infinity | 1.035 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -2.551E-03 | 2.643E-04 | -5.843E-05 | 0 | 0 | 0 | 0 |
| 2 | 0 | 2.856E-04 | 1.237E-04 | -2.392E-05 | 0 | 0 | 0 | 0 |
| 3 | -2.112 | 5.801E-03 | -3.784E-04 | -2.656E-04 | 7.712E-05 | 0 | 0 | 0 |
| 4 | 2.494 | 1.944E-02 | -8.731E-03 | 2.457E-03 | -2.706E-04 | 0 | 0 | 0 |
| 6 | 0 | -1.484E-02 | 4.76E-03 | -1.64E-03 | 2.789E-04 | 1.831E-05 | 0 | 0 |
| 7 | -5.961 | 3.12E-03 | 5.392E-03 | -2.763E-03 | 7.058E-04 | -4.676E-05 | 0 | 0 |
| 8 | 0 | -1.762E-02 | 6.79E-04 | 6.47E-04 | -1.33E-04 | 8.19E-06 | 0 | 0 |
| 9 | 0 | -1.362E-02 | -2.879E-04 | 2.145E-04 | -1.393E-05 | 1.323E-07 | 0 | 0 |
| 10 | 0 | 3.006E-03 | 8.973E-05 | -3.493E-04 | 6.337E-05 | -3.514E-06 | 0 | 0 |
| 11 | -3.718 | -1.242E-02 | 3.382E-03 | -6.125E-04 | 8.603E-05 | -4.785E-06 | -6.993E-08 | 9.925E-09 |
| 12 | 0 | -1.25E-02 | 9.237E-04 | -1.58E-05 | 1.965E-08 | -4.039E-08 | 2.202E-09 | -3.111E-11 |
| 13 | -5.994 | -9.937E-03 | 9.963E-04 | -7.818E-05 | 3.591E-06 | -8.824E-08 | 9.126E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.788 | mm | 0.0272 | printed | TABLE-US-00010 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.2 deg | 5.98 | mm | 0.12 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
