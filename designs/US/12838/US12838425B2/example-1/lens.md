# Camera lens, 14 elements, 24.72 mm, f/1.44

- lens: US12838425B2/example-1
- source: US12838425B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24.72
- f_number: 1.44
- half_field_deg: 37.03
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup apparatus".
It has 14 elements and 2 aspheric surfaces. The focal length is 24.72 mm at f/1.44, with a half
field of 37.03 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.03 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.181 | 1.3 | 1.69349 / 50.8 | element 1 |
| 2 | 23.707 | 11.39 | air |  |
| 3 | -44.34 | 1.21 | 1.497 / 81.5 | element 2 |
| 4 | 38.487 | 7.34 | air |  |
| 5 | 48.142 | 10.53 | 1.76385 / 48.5 | element 3 |
| 6 | -28.586 | 1.3 | 1.85478 / 24.8 | element 4 |
| 7 | -70.693 | 0.19 | air |  |
| 8 | 52.079 | 3.71 | 2.00069 / 25.5 | element 5 |
| 9 | 7495.352 | 1.3 | air |  |
| 10 | 52.308 | 1.29 | 1.77047 / 29.7 | element 6 |
| 11 | 34.606 | 9.12 | air |  |
| 12 | infinity | 9.81 | air | stop |
| 13 | -24.759 | 5.63 | 1.497 / 81.5 | element 7 |
| 14 | -15 | 1 | 1.77047 / 29.7 | element 8 |
| 15 | -175.025 | 0.59 | air |  |
| 16 | 63.764 | 7.59 | 1.497 / 81.5 | element 9 |
| 17 | -27.632 | 1.1 | air |  |
| 18 | 67.63 | 7.39 | 1.804 / 46.5 | element 10, asphere |
| 19 | -47.978 | 2 | air | asphere |
| 20 | 181.048 | 7.22 | 1.95375 / 32.3 | element 11 |
| 21 | -34.114 | 1.25 | 1.77047 / 29.7 | element 12 |
| 22 | 54.736 | 4.74 | air |  |
| 23 | -71.318 | 1.19 | 1.65412 / 39.7 | element 13 |
| 24 | 138.028 | 2.75 | 1.92286 / 20.9 | element 14 |
| 25 | -500.035 | 15.2 | air |  |
| 26 | infinity | 1 | 1.51633 / 64.1 |  |
| 27 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 18 | 0 | -5.65304E-06 | 5.53536E-09 | -3.00386E-11 | 9.16452E-14 | -2.01097E-16 |
| 19 | 0 | 6.31684E-06 | 4.5168E-09 | -2.25389E-11 | 9.25935E-14 | -1.87097E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.72 | mm | 0.0989 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 17.2 | mm | 0.0688 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.03 deg | 18.64 | mm | 0.373 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih` (calculated 16.6035): the printed height is that without distortion.
