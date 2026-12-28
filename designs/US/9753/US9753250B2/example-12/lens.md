# Camera lens, 13 elements, 36 mm, f/1.43

- lens: US9753250B2/example-12
- source: US9753250B2
- example: Example 12, TABLE-US-00012 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36
- f_number: 1.43
- half_field_deg: 33.15
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by OLYMPUS CORPORATION from the patent "Wide angle lens and image pickup apparatus
using the same". It has 13 elements and 4 aspheric surfaces. The focal length is 36 mm at f/1.43,
with a half field of 33.15 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.145 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 80.03 | 2 | 1.48749 / 70.23 | element 1 |
| 2 | 24.79 | 10.08 | air |  |
| 3 | 11434.72 | 1.5 | 1.497 / 81.54 | element 2, asphere |
| 4 | 69.506 | 4 | air | asphere |
| 5 | 1083.435 | 5.28 | 1.85135 / 40.1 | element 3 |
| 6 | -45.28 | 1.5 | 1.51823 / 58.9 | element 4 |
| 7 | -611.836 | 12.99 | air |  |
| 8 | -30.701 | 1.5 | 1.6398 / 34.46 | element 5 |
| 9 | -71.987 | 0.2 | air |  |
| 10 | -606.938 | 6.6 | 1.72916 / 54.68 | element 6 |
| 11 | -45.343 | 0.2 | air |  |
| 12 | 188.812 | 7.15 | 1.72916 / 54.68 | element 7 |
| 13 | -59.131 | 0.2 | air |  |
| 14 | 71.464 | 9.43 | 1.497 / 81.61 | element 8 |
| 15 | -42.688 | 1.5 | 1.85478 / 24.8 | element 9 |
| 16 | -161.815 | 1 | air |  |
| 17 | infinity | 4 | air | stop |
| 18 | 134.409 | 1.5 | 1.58313 / 59.38 | element 10, asphere |
| 19 | 26.958 | 13.18 | air | asphere |
| 20 | 65.232 | 6.71 | 1.72916 / 54.68 | element 11 |
| 21 | -53.288 | 1.27 | air |  |
| 22 | 31.796 | 2 | 1.85478 / 24.8 | element 12 |
| 23 | 26.344 | 13.14 | air |  |
| 24 | -33.487 | 1.5 | 1.85478 / 24.8 | element 13 |
| 25 | -43.024 | 13.06 | air |  |
| 26 | infinity | 2.5 | 1.51633 / 64.14 |  |
| 27 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -7.05141E-06 | 4.10562E-09 | 0 |
| 4 | 0 | -1.51948E-06 | 1.38816E-09 | 1.13645E-11 |
| 18 | 0 | -5.54541E-06 | 0 | 0 |
| 19 | 0 | -4.04947E-06 | -4.34102E-09 | -1.06011E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36 | mm | 0.144 | printed | TABLE-US-00012 or the text next to it |
| ih | image height of the chief ray, magnitude | 33.145 deg | 21.633 | mm | 0.433 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
