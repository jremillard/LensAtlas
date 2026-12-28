# Camera lens, 15 elements, 1 mm, f/2.44

- lens: US9746638B2/example-1
- source: US9746638B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.44
- half_field_deg: 13.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
15 elements and 2 aspheric surfaces. The focal length is 1 mm at f/2.44, with a half field of 13.4
degrees.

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
- Half field: 13.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.63204 | 0.091 | 2.001 / 29.13 | element 1 |
| 2 | 2.2647 | 0.003 | air |  |
| 3 | 0.53092 | 0.042 | 1.43875 / 94.94 | element 2 |
| 4 | 0.25894 | 0.179 | air |  |
| 5 | -0.43611 | 0.033 | 1.72825 / 28.46 | element 3 |
| 6 | 0.97373 | 0.003 | air |  |
| 7 | 1.19506 | 0.069 | 1.741 / 52.64 | element 4 |
| 8 | -0.36029 | 0.036 | air |  |
| 9 | -0.27528 | 0.033 | 1.80518 / 25.42 | element 5 |
| 10 | 1.04268 | 0.112 | 1.91082 / 35.25 | element 6 |
| 11 | -0.38714 | 0.003 | air |  |
| 12 | -3.78334 | 0.033 | 1.6398 / 34.47 | element 7 |
| 13 | -7.14791 | 0.003 | air |  |
| 14 | 1.6057 | 0.033 | 1.95375 / 32.32 | element 8 |
| 15 | -5.97366 | 0.003 | air |  |
| 16 | infinity | 0.082 | air | stop |
| 17 | -2.27046 | 0.033 | 1.89286 / 20.36 | element 9 |
| 18 | -0.80135 | 0.033 | 1.881 / 40.14 | element 10 |
| 19 | 0.81707 | 0.01 | air |  |
| 20 | -112209.5787 | 0.033 | 1.7432 / 49.29 | element 11, asphere |
| 21 | -2.64435 | 0.65 | air | asphere |
| 22 | 18.82478 | 0.053 | 1.43875 / 94.94 | element 12 |
| 23 | -0.96415 | 0.003 | air |  |
| 24 | 4.56711 | 0.035 | 1.91082 / 35.25 | element 13 |
| 25 | -2.64812 | 0.003 | air |  |
| 26 | 0.81084 | 0.061 | 1.497 / 81.54 | element 14 |
| 27 | 5.33412 | 0.003 | air |  |
| 28 | 0.52444 | 0.034 | 1.84666 / 23.78 | element 15 |
| 29 | 0.40902 | 0.372 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 20 | -53864616000000 | 1.0712889E+01 | 8.1918456E+01 | -3.7482135E+02 | 1.5318435E+04 |
| 21 | -100.124092 | 9.7459703E+00 | 1.1295672E+02 | -8.8666278E+02 | 2.7944816E+04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
