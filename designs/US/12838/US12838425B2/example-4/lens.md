# Camera lens, 13 elements, 48.61 mm, f/1.44

- lens: US12838425B2/example-4
- source: US12838425B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 48.61
- f_number: 1.44
- half_field_deg: 23.99
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup apparatus".
It has 13 elements and 2 aspheric surfaces. The focal length is 48.61 mm at f/1.44, with a half
field of 23.99 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.99 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -77.699 | 1.1 | 1.72047 / 34.7 | element 1 |
| 2 | 65.828 | 6.03 | air |  |
| 3 | 717.957 | 1.5 | 1.77047 / 29.7 | element 2 |
| 4 | 33.249 | 13.6 | 1.76385 / 48.5 | element 3 |
| 5 | -117.421 | 0.21 | air |  |
| 6 | 54.033 | 7.93 | 2.00069 / 25.5 | element 4 |
| 7 | -320.908 | 3.37 | air |  |
| 8 | 99.154 | 1.3 | 1.65412 / 39.7 | element 5 |
| 9 | 58.728 | 14.26 | air |  |
| 10 | infinity | 12.72 | air | stop |
| 11 | -28.46 | 5.37 | 1.497 / 81.5 | element 6 |
| 12 | -21.8 | 1 | 1.85478 / 24.8 | element 7 |
| 13 | -125.854 | 0.1 | air |  |
| 14 | 53.605 | 8.84 | 1.497 / 81.5 | element 8 |
| 15 | -43.06 | 3.29 | air |  |
| 16 | 131.304 | 6.95 | 1.804 / 46.5 | element 9, asphere |
| 17 | -47.702 | 2.01 | air | asphere |
| 18 | 68.927 | 8.62 | 1.83481 / 42.7 | element 10 |
| 19 | -36.506 | 1.25 | 1.74951 / 35.3 | element 11 |
| 20 | 30.422 | 7.72 | air |  |
| 21 | -46.017 | 1.2 | 1.6134 / 44.3 | element 12 |
| 22 | 38.811 | 5.73 | 1.92286 / 20.9 | element 13 |
| 23 | -5026.441 | 13.98 | air |  |
| 24 | infinity | 1 | 1.51633 / 64.1 |  |
| 25 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 16 | 0 | -5.58992E-06 | -5.81792E-10 | 2.77849E-12 | -3.56043E-15 | 8.7491E-17 |
| 17 | 0 | 2.98915E-06 | -2.19539E-09 | 1.86567E-11 | -5.02691E-14 | 1.50963E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 48.61 | mm | 0.194 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 15.98 | mm | 0.0639 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 23.99 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih` (calculated 20.9028): the printed height is that without distortion.
