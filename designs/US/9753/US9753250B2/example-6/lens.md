# Camera lens, 13 elements, 12.34 mm, f/2

- lens: US9753250B2/example-6
- source: US9753250B2
- example: Example 6, TABLE-US-00006 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.34
- f_number: 2
- half_field_deg: 44.42
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by OLYMPUS CORPORATION from the patent "Wide angle lens and image pickup apparatus
using the same". It has 13 elements and 4 aspheric surfaces. The focal length is 12.34 mm at f/2,
with a half field of 44.42 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 44.42 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.269 | 0.8 | 1.51633 / 64.14 | element 1 |
| 2 | 9 | 2.88 | air |  |
| 3 | 14.875 | 0.98 | 1.60738 / 56.81 | element 2 |
| 4 | 8.602 | 6.46 | air |  |
| 5 | -12590.205 | 2.32 | 1.90366 / 31.32 | element 3 |
| 6 | -27.922 | 1.27 | air |  |
| 7 | -25.069 | 0.51 | 1.85026 / 32.27 | element 4 |
| 8 | 19.618 | 0 | 1.56384 / 60.67 | element 5 |
| 9 | 19.618 | 2.96 | 1.67003 / 47.23 | element 6 |
| 10 | -42.674 | 0.36 | air |  |
| 11 | 21.47 | 4.49 | 1.58313 / 59.38 | element 7, asphere |
| 12 | -12.776 | 1 | air | asphere |
| 13 | infinity | 2.5 | air | stop |
| 14 | -49.968 | 0.4 | 1.51633 / 64.14 | element 8 |
| 15 | 14.018 | 3.41 | air |  |
| 16 | 15.136 | 4.1 | 1.59522 / 67.74 | element 9 |
| 17 | -25.857 | 1.02 | air |  |
| 18 | 1031.459 | 2.16 | 1.883 / 40.76 | element 10 |
| 19 | -20.413 | 0 | 1.56384 / 60.67 | element 11 |
| 20 | -20.413 | 0.5 | 1.80518 / 25.42 | element 12 |
| 21 | 25.428 | 1.24 | air |  |
| 22 | 179.815 | 1.48 | 1.8061 / 40.92 | element 13, asphere |
| 23 | -81.78 | 8.99 | air | asphere |
| 24 | infinity | 0.65 | 1.51633 / 64.14 |  |
| 25 | infinity | 0.85 | air |  |
| 26 | infinity | 1.9 | 1.5231 / 54.49 |  |
| 27 | infinity | 0.76 | 1.513 / 64.12 |  |
| 28 | infinity | 0.45 | air |  |
| 29 | infinity | 0.8 | 1.507 / 63.37 |  |
| 30 | infinity | 0.75 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 0 | -5.51305E-05 | -2.14822E-07 | 0 |
| 12 | 0 | 4.41151E-05 | 0 | 0 |
| 22 | 0 | -7.18975E-05 | 1.13351E-06 | -1.62817E-08 |
| 23 | 0 | 4.15279E-05 | 1.19588E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.34 | mm | 0.0494 | printed | TABLE-US-00006 or the text next to it |
| ih | image height of the chief ray, magnitude | 44.42 deg | 10.815 | mm | 0.216 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
