# Camera lens, 10 elements, 24 mm, f/2.09

- lens: US9753250B2/example-2
- source: US9753250B2
- example: Example 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24
- f_number: 2.09
- half_field_deg: 44.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by OLYMPUS CORPORATION from the patent "Wide angle lens and image pickup apparatus
using the same". It has 10 elements and 5 aspheric surfaces. The focal length is 24 mm at f/2.09,
with a half field of 44.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 44.195 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 126.45 | 1.5 | 1.48749 / 70.23 | element 1 |
| 2 | 14.179 | 12.47 | air |  |
| 3 | -56.924 | 2.35 | 1.65412 / 39.68 | element 2 |
| 4 | -30.474 | 3.09 | air |  |
| 5 | -28.811 | 1.5 | 1.58313 / 59.38 | element 3, asphere |
| 6 | -52.699 | 2.77 | air | asphere |
| 7 | -132.376 | 1.5 | 1.76182 / 26.52 | element 4 |
| 8 | 54.092 | 3.88 | 1.741 / 52.64 | element 5 |
| 9 | -42.651 | 0.15 | air |  |
| 10 | 143.73 | 4.7 | 1.59282 / 68.63 | element 6 |
| 11 | -23.577 | 1 | air |  |
| 12 | infinity | 4.38 | air | stop |
| 13 | 60.629 | 1.2 | 1.58313 / 59.38 | element 7, asphere |
| 14 | 23.225 | 7.79 | air | asphere |
| 15 | 52.626 | 5.67 | 1.59282 / 68.63 | element 8 |
| 16 | -26.806 | 1.31 | air |  |
| 17 | 306.521 | 2.51 | 1.8061 / 40.92 | element 9, asphere |
| 18 | -48.526 | 1.5 | 1.68893 / 31.07 | element 10 |
| 19 | 26.673 | 20.23 | air |  |
| 20 | infinity | 2.5 | 1.51633 / 64.14 |  |
| 21 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | -2.86415E-05 | 4.34724E-07 | -1.59795E-09 |
| 6 | 0 | 1E-05 | 4.51856E-07 | -1.41922E-09 |
| 13 | 0 | 7.5582E-06 | -8.73422E-08 | 0 |
| 14 | 0 | 1.32833E-05 | -7.83359E-08 | 0 |
| 17 | 0 | -1.74249E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24 | mm | 0.096 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 44.195 deg | 21.633 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
