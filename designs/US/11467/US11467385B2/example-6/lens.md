# Camera lens, 15 elements, 87.58 mm, f/2.92

- lens: US11467385B2/example-6
- source: US11467385B2
- example: Numerical Example 6, TABLE-US-00006 in text.md
- type: camera lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 87.58
- f_number: 2.92
- half_field_deg: 13.88
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and imaging apparatus
including the same". It has 15 elements and 2 aspheric surfaces. The focal length is 87.58 mm at
f/2.92, with a half field of 13.88 degrees.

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
- Half field: 13.88 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 500 | 3.41 | 1.59282 / 68.6 | element 1 |
| 2 | -157.319 | 0.1 | air |  |
| 3 | 50.189 | 5.3 | 1.72916 / 54.7 | element 2 |
| 4 | -986.012 | 1.29 | air | asphere |
| 5 | -219.904 | 1.06 | 1.92286 / 20.9 | element 3 |
| 6 | 228.546 | 0.03 | air |  |
| 7 | 117.713 | 1.36 | 2.00069 / 25.5 | element 4 |
| 8 | 49.166 | -0.07 | air |  |
| 9 | 41.015 | 6.89 | 1.59522 / 67.7 | element 5 |
| 10 | -83.063 | 0.61 | air |  |
| 11 | 1295.851 | 0.94 | 1.816 / 46.6 | element 6 |
| 12 | 29.227 | 5.23 | air |  |
| 13 | -55.392 | 0.63 | 1.6935 / 50.8 | element 7 |
| 14 | 29.582 | 4.14 | 1.92286 / 20.9 | element 8 |
| 15 | 539.95 | 28.36 | air |  |
| 16 | infinity | 1.79 | air | stop |
| 17 | 106.286 | 5.53 | 1.59522 / 67.7 | element 9 |
| 18 | -43.684 | 3.02 | air | asphere |
| 19 | 62.655 | 6.12 | 1.59522 / 67.7 | element 10 |
| 20 | -30.037 | 0.94 | 2.00069 / 25.5 | element 11 |
| 21 | -54.423 | 0.97 | air |  |
| 22 | -42.852 | 1.08 | 1.59282 / 68.6 | element 12 |
| 23 | 40.106 | 20.65 | air |  |
| 24 | -181.857 | 4.82 | 1.6993 / 51.1 | element 13 |
| 25 | -34.638 | 37.8 | air |  |
| 26 | -66.535 | 1.19 | 2.00069 / 25.5 | element 14 |
| 27 | 94.11 | 1.29 | air |  |
| 28 | 94.11 | 3.22 | 1.48749 / 70.2 | element 15 |
| 29 | -300 | 12.27 | air |  |
| 30 | infinity | 1.5 | 1.51633 / 64.1 |  |
| 31 | infinity | 0.44 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | 2.58513E-06 | -4.47243E-10 | 1.68012E-12 |
| 18 | 0 | 9.95902E-07 | -3.39682E-11 | -1.43118E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 87.58 | mm | 0.35 | printed | TABLE-US-00006 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 13.7 | mm | 0.0548 | printed | TABLE-US-00006 or the text next to it |
| ih | image height of the chief ray, magnitude | 13.88 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
