# Camera lens, 14 elements, 1 mm, f/2.4

- lens: US9746638B2/example-3
- source: US9746638B2
- example: Example 3, TABLE-US-00007 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.4
- half_field_deg: 13.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
14 elements and 2 aspheric surfaces. The focal length is 1 mm at f/2.4, with a half field of 13.6
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 13.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.66437 | 0.167 | 2.001 / 29.13 | element 1 |
| 2 | 2.55019 | 0.006 | air |  |
| 3 | 2.11546 | 0.042 | 1.43875 / 94.94 | element 2 |
| 4 | 0.28759 | 0.232 | air |  |
| 5 | -82.15544 | 0.066 | 1.741 / 52.64 | element 3 |
| 6 | -0.35545 | 0.033 | 1.89286 / 20.36 | element 4 |
| 7 | -0.93329 | 0.072 | air |  |
| 8 | -0.33083 | 0.035 | 1.85478 / 24.8 | element 5 |
| 9 | 3.14894 | 0.065 | 1.66672 / 48.32 | element 6 |
| 10 | -0.48834 | 0.025 | air |  |
| 11 | -1.45113 | 0.05 | 1.95375 / 32.32 | element 7 |
| 12 | -0.46852 | 0.003 | air |  |
| 13 | 1.17858 | 0.033 | 1.95375 / 32.32 | element 8 |
| 14 | 15.91691 | 0.003 | air |  |
| 15 | infinity | 0.082 | air | stop |
| 16 | 26.48657 | 0.033 | 1.755 / 52.32 | element 9 |
| 17 | 0.44493 | 0.032 | air |  |
| 18 | -42.62703 | 0.033 | 1.51633 / 64.06 | element 10, asphere |
| 19 | -9.34225 | 0.469 | air | asphere |
| 20 | 2.81287 | 0.062 | 1.95375 / 32.32 | element 11 |
| 21 | -0.97311 | 0.005 | air |  |
| 22 | 1.12226 | 0.033 | 1.90366 / 31.31 | element 12 |
| 23 | 2.63299 | 0.018 | air |  |
| 24 | -6.61629 | 0.054 | 1.95375 / 32.32 | element 13 |
| 25 | -0.747 | 0.033 | 1.80518 / 25.42 | element 14 |
| 26 | 1.03374 | 0.364 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 18 | 51533.294 | 7.8635298E+00 | 1.6321118E+01 | -1.4441207E+03 | 2.5589291E+04 |
| 19 | -2857.5398 | 7.8214244E+00 | -1.5802662E+01 | -3.1108658E+00 | 1.0379843E+03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
