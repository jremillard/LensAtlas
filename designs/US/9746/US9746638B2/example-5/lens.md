# Camera lens, 13 elements, 1 mm, f/2.4

- lens: US9746638B2/example-5
- source: US9746638B2
- example: Example 5, TABLE-US-00013 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.4
- half_field_deg: 13.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
13 elements and 2 aspheric surfaces. The focal length is 1 mm at f/2.4, with a half field of 13.7
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 13.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.66618 | 0.109 | 1.90366 / 31.31 | element 1 |
| 2 | 2.32521 | 0.003 | air |  |
| 3 | 0.49859 | 0.042 | 1.43875 / 94.94 | element 2 |
| 4 | 0.27026 | 0.186 | air |  |
| 5 | -0.47502 | 0.034 | 1.6668 / 33.05 | element 3 |
| 6 | 0.79306 | 0.008 | air |  |
| 7 | 1.08352 | 0.088 | 1.691 / 54.82 | element 4 |
| 8 | -0.37047 | 0.04 | air |  |
| 9 | -0.27869 | 0.034 | 1.80518 / 25.42 | element 5 |
| 10 | 1.04828 | 0.128 | 1.91082 / 35.25 | element 6 |
| 11 | -0.39341 | 0.003 | air |  |
| 12 | 1.26997 | 0.034 | 1.91082 / 35.25 | element 7 |
| 13 | 13.57534 | 0.003 | air |  |
| 14 | infinity | 0.082 | air | stop |
| 15 | -2.24435 | 0.034 | 1.89286 / 20.36 | element 8 |
| 16 | -0.86537 | 0.034 | 1.881 / 40.14 | element 9 |
| 17 | 1.14123 | 0.01 | air |  |
| 18 | -4.11205 | 0.034 | 1.7432 / 49.29 | element 10, asphere |
| 19 | -2.76622 | 0.604 | air | asphere |
| 20 | -13.72277 | 0.066 | 1.43875 / 94.94 | element 11 |
| 21 | -0.72467 | 0.003 | air |  |
| 22 | 0.59499 | 0.083 | 1.48749 / 70.24 | element 12 |
| 23 | -23.06729 | 0.003 | air |  |
| 24 | 0.57517 | 0.063 | 1.54072 / 47.23 | element 13 |
| 25 | 0.3627 | 0.384 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 18 | 278.45507 | 1.4495994E+01 | 1.2274345E+02 | -2.1097548E+03 | 2.3428469E+04 |
| 19 | -498.969 | 1.1336837E+01 | 1.9652043E+02 | -2.7107758E+03 | 2.8670177E+04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
