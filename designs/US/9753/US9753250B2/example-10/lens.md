# Camera lens, 12 elements, 27.72 mm, f/2.03

- lens: US9753250B2/example-10
- source: US9753250B2
- example: Example 10, TABLE-US-00010 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 27.72
- f_number: 2.03
- half_field_deg: 40.08
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by OLYMPUS CORPORATION from the patent "Wide angle lens and image pickup apparatus
using the same". It has 12 elements and 4 aspheric surfaces. The focal length is 27.72 mm at f/2.03,
with a half field of 40.08 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.08 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -229.404 | 1.5 | 1.51633 / 64.14 | element 1 |
| 2 | 17.058 | 10.63 | air |  |
| 3 | 61.186 | 4.5 | 1.90366 / 31.32 | element 2 |
| 4 | -51.235 | 2.45 | air |  |
| 5 | -31.742 | 0.98 | 1.84666 / 23.78 | element 3 |
| 6 | 124.145 | 0.01 | 1.56384 / 60.67 | element 4 |
| 7 | 124.145 | 3.12 | 1.60738 / 56.81 | element 5 |
| 8 | -109.204 | 0.7 | air |  |
| 9 | 32.689 | 6.4 | 1.58313 / 59.38 | element 6, asphere |
| 10 | -26.758 | 1 | air | asphere |
| 11 | infinity | 3.5 | air | stop |
| 12 | -108.968 | 0.6 | 1.51633 / 64.14 | element 7 |
| 13 | 21.119 | 7.07 | air |  |
| 14 | 27.361 | 5.09 | 1.58913 / 61.14 | element 8 |
| 15 | -42.941 | 1.98 | air |  |
| 16 | 61.446 | 4.38 | 1.883 / 40.76 | element 9 |
| 17 | -30 | 0.01 | 1.56384 / 60.67 | element 10 |
| 18 | -30 | 1 | 1.72151 / 29.23 | element 11 |
| 19 | 34.461 | 3.54 | air |  |
| 20 | -37.676 | 1.5 | 1.8061 / 40.92 | element 12, asphere |
| 21 | -80.455 | 16.48 | air | asphere |
| 22 | infinity | 2.5 | 1.51633 / 64.14 |  |
| 23 | infinity | 1.03 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | -1.04649E-05 | -7.31753E-09 | 0 | 0 |
| 10 | 0 | 7.07025E-06 | 0 | 0 | 0 |
| 20 | 0 | 1.07315E-05 | -1.19697E-07 | 7.18235E-10 | -4.44476E-12 |
| 21 | 0 | 3.97259E-05 | -3.36777E-09 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 27.72 | mm | 0.111 | printed | TABLE-US-00010 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.08 deg | 21.633 | mm | 0.433 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
