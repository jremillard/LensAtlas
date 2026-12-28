# Camera lens, 14 elements, 36 mm, f/1.42

- lens: US12455430B2/example-21
- source: US12455430B2
- example: Example 21, TABLE-US-00021 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36
- f_number: 1.42
- half_field_deg: 31.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Optical system, optical apparatus, and method of
manufacturing optical system". It has 14 elements and 4 aspheric surfaces. The focal length is 36 mm
at f/1.42, with a half field of 31.2 degrees.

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
- Half field: 31.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2103.9132 | 2 | 1.67884 / 31.5 | element 1 |
| 2 | 35.70457 | 7.893 | air |  |
| 3 | 323.10172 | 2.5 | 1.49086 / 69.1 | element 2 |
| 4 | 67.22138 | 5.5 | 1.94595 / 18 | element 3 |
| 5 | 787.71792 | 7.911 | air |  |
| 6 | -39.04627 | 2 | 1.69166 / 30.1 | element 4 |
| 7 | 213.89102 | 0.1 | air |  |
| 8 | 137.58827 | 12 | 1.85135 / 40.1 | element 5, asphere |
| 9 | -47.56574 | 0.2 | air | asphere |
| 10 | 39.72534 | 7 | 1.83481 / 42.7 | element 6 |
| 11 | 181.9405 | 2.13 | air |  |
| 12 | 117.83429 | 1.5 | 1.7552 / 27.6 | element 7 |
| 13 | 23.80746 | 9 | 1.59319 / 67.9 | element 8 |
| 14 | 183.46004 | 3.5 | air |  |
| 15 | infinity | 16.614 | air | stop |
| 16 | -34.21404 | 1 | 1.6727 / 32.2 | element 9 |
| 17 | -122.91319 | 2 | air |  |
| 18 | -86.16442 | 3.5 | 1.77377 / 47.2 | element 10, asphere |
| 19 | -48.56224 | 2.416 | air |  |
| 20 | 1800.154 | 5.5 | 1.59319 / 67.9 | element 11 |
| 21 | -42.45537 | 0.5 | air |  |
| 22 | -100 | 6.5 | 1.59319 / 67.9 | element 12 |
| 23 | -30.05033 | 0.5 | air |  |
| 24 | 39.40559 | 3 | 1.94595 / 18 | element 13 |
| 25 | 34.37457 | 9.136 | air |  |
| 26 | -44.57372 | 1.5 | 1.64769 / 33.7 | element 14, asphere |
| 27 | infinity | 7 | air |  |
| 28 | infinity | 1.6 | 1.5168 / 63.9 |  |
| 29 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | 3.90875E-07 | 5.99792E-10 | -1.78965E-12 | 1.89102E-15 |
| 9 | 0 | 5.52339E-07 | 1.1382E-09 | -1.99242E-12 | 2.23323E-15 |
| 18 | 0 | -1.62045E-05 | -1.75085E-08 | 3.19334E-11 | -3.05989E-13 |
| 26 | 0 | -1.48857E-06 | -3.936E-09 | 2.22864E-12 | -4.82017E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36 | mm | 0.144 | printed | TABLE-US-00021 or the text next to it |
| ih | image height of the chief ray, magnitude | 31.2 deg | 21.7 | mm | 0.434 | printed | TABLE-US-00021 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 9.965 | mm | 0.0399 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, back
  focus.
