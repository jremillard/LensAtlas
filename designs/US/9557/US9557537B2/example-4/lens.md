# Wide-angle lens, 17 elements, 1 mm, f/2.4

- lens: US9557537B2/example-4
- source: US9557537B2
- example: Example 4, TABLE-US-00010 in text.md
- type: wide-angle lens
- elements: 17
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.4
- half_field_deg: 49.7
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Zoom lens for projection and
projection-type display apparatus". It has 17 elements and 2 aspheric surfaces. The focal length is
1 mm at f/2.4, with a half field of 49.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 49.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -6.2196 | 0.6097 | 1.491 / 57.58 | element 1, asphere |
| 2 | -36.5359 | 0.087 | air | asphere |
| 3 | 5.0472 | 0.2613 | 1.63854 / 55.38 | element 2 |
| 4 | 2.5658 | 1.8304 | air |  |
| 5 | -11.5417 | 0.2612 | 1.7725 / 49.6 | element 3 |
| 6 | 4.5938 | 2.2287 | air |  |
| 7 | 17.2394 | 0.2613 | 1.72342 / 37.95 | element 4 |
| 8 | 5.8448 | 1.1719 | air |  |
| 9 | -29.7665 | 0.3752 | 1.51633 / 64.14 | element 5 |
| 10 | -10.5419 | 1.527 | air |  |
| 11 | 13.6744 | 0.513 | 1.69895 / 30.13 | element 6 |
| 12 | -16.1425 | 0.0261 | air |  |
| 13 | 9.7734 | 0.3555 | 1.51633 / 64.14 | element 7 |
| 14 | 50.1441 | 0.4897 | air |  |
| 15 | -15.9757 | 0.2177 | 1.618 / 63.33 | element 8 |
| 16 | 4.9567 | 0.837 | 1.51742 / 52.43 | element 9 |
| 17 | -10.5684 | 4.5357 | air |  |
| 18 | 8.9798 | 0.2177 | 1.80518 / 25.42 | element 10 |
| 19 | 4.9739 | 0.4731 | 1.48749 / 70.23 | element 11 |
| 20 | -7.236 | 0.073 | air |  |
| 21 | 3.263 | 0.2178 | 1.48749 / 70.23 | element 12 |
| 22 | 8.1186 | 0.3634 | air |  |
| 23 | -4.2634 | 0.2176 | 1.7725 / 49.6 | element 13 |
| 24 | 2.004 | 0.0261 | air |  |
| 25 | 2.1068 | 0.6689 | 1.48749 / 70.23 | element 14 |
| 26 | -34.37 | 0.026 | air |  |
| 27 | 2.7143 | 0.7181 | 1.51633 / 64.14 | element 15 |
| 28 | -3.632 | 0.026 | air |  |
| 29 | 5.6565 | 0.2177 | 1.804 / 46.57 | element 16 |
| 30 | 1.621 | 0.0262 | air |  |
| 31 | 1.6931 | 0.3727 | 1.48749 / 70.23 | element 17 |
| 32 | -8.7092 | 3.8559 | air |  |
| 33 | infinity | 0.2613 | 1.50847 / 61.19 |  |
| 34 | infinity | -0.008264 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.2 | 2.7939E-02 | 1.92791E-02 | -7.87799E-03 | 4.64334E-04 | 2.28302E-04 | -1.8907E-05 | -5.29021E-06 |
| 2 | -3.79783 | 3.03502E-02 | 1.18665E-02 | -3.26065E-03 | -6.86222E-04 | 1.57048E-05 | 3.72723E-05 | 5.52133E-06 |

| surface | A10 | A11 | A12 | A13 |
|---|---|---|---|---|
| 1 | 1.54267E-07 | 1.04885E-07 | 4.92499E-09 | -1.00277E-09 |
| 2 | -3.21457E-07 | -4.53422E-08 | -1.34212E-07 | 1.90486E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00010 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 4.029 | mm | 0.0161 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
