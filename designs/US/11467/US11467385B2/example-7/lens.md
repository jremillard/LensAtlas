# Camera lens, 13 elements, 100 mm, f/2.92

- lens: US11467385B2/example-7
- source: US11467385B2
- example: Numerical Example 7, TABLE-US-00007 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.92
- half_field_deg: 12.21
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and imaging apparatus
including the same". It has 13 elements and 2 aspheric surfaces. The focal length is 100 mm at
f/2.92, with a half field of 12.21 degrees.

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
- Half field: 12.21 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.145 | 5 | 1.43875 / 94.9 | element 1 |
| 2 | -681.596 | 2 | 1.65412 / 39.7 | element 2 |
| 3 | 60.273 | 14.84 | air |  |
| 4 | 41.198 | 5.9 | 1.883 / 40.8 | element 3 |
| 5 | -591.996 | 0.11 | air |  |
| 6 | 48.387 | 1.11 | 1.963 / 24.1 | element 4, asphere |
| 7 | 24.644 | 7.2 | 1.59522 / 67.7 | element 5 |
| 8 | -440.997 | 0.82 | air |  |
| 9 | -262.028 | 1.11 | 1.6516 / 58.5 | element 6 |
| 10 | 16.355 | 4.56 | 1.8081 / 22.8 | element 7 |
| 11 | 27.78 | 3.29 | air |  |
| 12 | infinity | 0.36 | air |  |
| 13 | infinity | 0.79 | air | stop |
| 14 | -406.85 | 0.8 | 1.618 / 63.3 | element 8 |
| 15 | 46.406 | 14.96 | air |  |
| 16 | 105.635 | 1.38 | 1.85896 / 22.7 | element 9, asphere |
| 17 | 24.111 | 8.22 | 1.8919 / 37.1 | element 10 |
| 18 | -39.767 | 1.46 | air |  |
| 19 | 103.411 | 1.18 | 1.963 / 24.1 | element 11 |
| 20 | 32.474 | 14.43 | air |  |
| 21 | -25.796 | 4.5 | 1.9165 / 31.6 | element 12 |
| 22 | -78.407 | 0.19 | air |  |
| 23 | -323.723 | 8.89 | 1.72825 / 28.5 | element 13 |
| 24 | -29.595 | 29.07 | air |  |
| 25 | infinity | 1.5 | 1.51633 / 64.1 |  |
| 26 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | 0 | -2.44854E-06 | -1.4586E-09 | -3.67049E-12 |
| 16 | 0 | -8.81694E-06 | -2.05356E-09 | -7.4775E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 30.36 | mm | 0.121 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 12.21 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
