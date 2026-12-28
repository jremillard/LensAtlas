# Camera lens, 12 elements, 23.828 mm, f/1.85

- lens: US11782252B2/example-2
- source: US11782252B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 23.828
- f_number: 1.85
- half_field_deg: 42.24
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image capturing
apparatus including the same". It has 12 elements and 4 aspheric surfaces. The focal length is
23.828 mm at f/1.85, with a half field of 42.24 degrees.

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
- Half field: 42.236 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.302 | 2.3 | 1.72916 / 54.7 | element 1 |
| 2 | 18.837 | 9.46 | air |  |
| 3 | 192.069 | 2 | 1.58313 / 59.4 | element 2, asphere |
| 4 | 21.648 | 5.37 | air | asphere |
| 5 | 32.26 | 4.74 | 2.0033 / 28.3 | element 3 |
| 6 | 181.053 | 8.36 | air |  |
| 7 | -27.832 | 1.15 | 1.57501 / 41.5 | element 4 |
| 8 | 81.052 | 1.8 | air |  |
| 9 | 49.059 | 4.46 | 1.95375 / 32.3 | element 5 |
| 10 | -59.546 | 4.95 | air |  |
| 11 | infinity | 1.3 | air | stop |
| 12 | 44.003 | 6.61 | 1.497 / 81.5 | element 6 |
| 13 | -21.435 | 1.2 | 2.00272 / 19.3 | element 7 |
| 14 | -625.448 | 6.95 | air |  |
| 15 | 26.657 | 5.64 | 1.55032 / 75.5 | element 8 |
| 16 | -84.498 | 3.44 | air |  |
| 17 | 33.612 | 3.19 | 1.95906 / 17.5 | element 9 |
| 18 | 86.792 | 3.67 | air |  |
| 19 | -239.189 | 1.3 | 1.59551 / 39.2 | element 10 |
| 20 | 43.753 | 4.63 | air |  |
| 21 | -148.322 | 1.7 | 1.88202 / 37.2 | element 11, asphere |
| 22 | 151.19 | 0.2 | air | asphere |
| 23 | 31.79 | 4.33 | 1.497 / 81.5 | element 12 |
| 24 | 68.006 | 14.04 | air |  |
| 25 | infinity | 1 | 1.51633 / 64.1 |  |
| 26 | infinity | 1.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 3.07061E-06 | -3.8909E-08 | 1.23138E-10 | -1.78838E-13 |
| 4 | 0 | -1.21348E-05 | -8.46786E-08 | 1.65727E-10 | -4.40418E-13 |
| 21 | 0 | -9.91373E-05 | 3.85534E-07 | -1.00779E-09 | 0 |
| 22 | 0 | -5.18193E-05 | 4.65235E-07 | -8.75909E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 23.828 | mm | 0.0953 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 15.9 | mm | 0.0636 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 42.236 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
