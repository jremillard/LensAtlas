# Camera lens, 12 elements, 28.83 mm, f/2.06

- lens: US9753250B2/example-1
- source: US9753250B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.83
- f_number: 2.06
- half_field_deg: 39.82
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by OLYMPUS CORPORATION from the patent "Wide angle lens and image pickup apparatus
using the same". It has 12 elements and 6 aspheric surfaces. The focal length is 28.83 mm at f/2.06,
with a half field of 39.82 degrees.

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
- Half field: 39.82 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.592 | 1.5 | 1.48749 / 70.23 | element 1 |
| 2 | 15.187 | 12.17 | air |  |
| 3 | -18 | 1.5 | 1.72903 / 54.04 | element 2, asphere |
| 4 | -35.265 | 0.15 | air | asphere |
| 5 | 70.566 | 5.99 | 1.741 / 52.64 | element 3 |
| 6 | -18.593 | 0.01 | 1.56384 / 60.67 | element 4 |
| 7 | -18.593 | 1.5 | 1.7552 / 27.51 | element 5 |
| 8 | -31.292 | 3.26 | air |  |
| 9 | 27086.843 | 3.5 | 1.59282 / 68.63 | element 6 |
| 10 | -28.799 | 1 | air |  |
| 11 | infinity | 4 | air | stop |
| 12 | 107.028 | 1.2 | 1.58313 / 59.38 | element 7, asphere |
| 13 | 24.102 | 8.61 | air | asphere |
| 14 | 54.272 | 4.9 | 1.59282 / 68.63 | element 8 |
| 15 | -32.908 | 0.15 | air |  |
| 16 | 53.73 | 5.27 | 1.816 / 46.62 | element 9 |
| 17 | -34.121 | 0.01 | 1.56384 / 60.67 | element 10 |
| 18 | -34.121 | 1.5 | 1.68893 / 31.07 | element 11 |
| 19 | 28.959 | 5.78 | air |  |
| 20 | -32.032 | 1.5 | 1.51633 / 64.14 | element 12, asphere |
| 21 | -93.059 | 13.01 | air | asphere |
| 22 | infinity | 2.5 | 1.51633 / 64.14 |  |
| 23 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 8.17008E-05 | -3.77791E-07 | 8.21314E-10 |
| 4 | 0 | 9.34278E-05 | -3.37945E-07 | 8.47818E-10 |
| 12 | 0 | 2.61538E-06 | -8.66244E-08 | 0 |
| 13 | 0 | 6.26854E-06 | -8.16297E-08 | 0 |
| 20 | 0 | -1.58883E-05 | 0 | 0 |
| 21 | 0 | 5.00041E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.83 | mm | 0.115 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.82 deg | 21.633 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
