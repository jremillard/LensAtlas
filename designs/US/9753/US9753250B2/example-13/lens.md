# Camera lens, 14 elements, 35.7 mm, f/1.45

- lens: US9753250B2/example-13
- source: US9753250B2
- example: Example 13, TABLE-US-00013 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 35.7
- f_number: 1.45
- half_field_deg: 33.95
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by OLYMPUS CORPORATION from the patent "Wide angle lens and image pickup apparatus
using the same". It has 14 elements and 3 aspheric surfaces. The focal length is 35.7 mm at f/1.45,
with a half field of 33.95 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.95 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 82.758 | 2 | 1.48749 / 70.23 | element 1 |
| 2 | 26.475 | 12.85 | air |  |
| 3 | -67.428 | 2 | 1.8061 / 40.92 | element 2 |
| 4 | -114.676 | 5.55 | air | asphere |
| 5 | 111.557 | 5.92 | 2.00178 / 19.32 | element 3 |
| 6 | -61.484 | 1.5 | 1.64769 / 33.79 | element 4 |
| 7 | 60.217 | 4.84 | air |  |
| 8 | -70.635 | 1.5 | 1.85478 / 24.8 | element 5 |
| 9 | 71.791 | 7.24 | 1.72916 / 54.68 | element 6 |
| 10 | -61.101 | 0.2 | air |  |
| 11 | 92.804 | 8.03 | 1.72916 / 54.68 | element 7 |
| 12 | -54.279 | 0.2 | air |  |
| 13 | 74.086 | 6.62 | 1.72916 / 54.68 | element 8 |
| 14 | -71.438 | 1.5 | 1.85478 / 24.8 | element 9 |
| 15 | 204.074 | 2 | air |  |
| 16 | infinity | 4 | air | stop |
| 17 | 147.149 | 1.5 | 1.58313 / 59.38 | element 10, asphere |
| 18 | 30.72 | 14.35 | air | asphere |
| 19 | 83.25 | 6.51 | 1.497 / 81.61 | element 11 |
| 20 | -47.602 | 0.2 | air |  |
| 21 | 59.033 | 5.11 | 1.72916 / 54.68 | element 12 |
| 22 | -417.245 | 0.2 | air |  |
| 23 | 40.393 | 2 | 1.54814 / 45.79 | element 13 |
| 24 | 23.631 | 11.12 | air |  |
| 25 | -53.621 | 1.5 | 1.54814 / 45.79 | element 14 |
| 26 | -250.939 | 13.06 | air |  |
| 27 | infinity | 2.5 | 1.51633 / 64.14 |  |
| 28 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | 5.07906E-06 | 9.51877E-10 | 5.55452E-12 |
| 17 | 0 | -2.57496E-06 | -5.11833E-09 | 0 |
| 18 | 0 | -5.01512E-07 | -6.36618E-09 | -8.84629E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 35.7 | mm | 0.143 | printed | TABLE-US-00013 or the text next to it |
| ih | image height of the chief ray, magnitude | 33.95 deg | 21.633 | mm | 0.433 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
