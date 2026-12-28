# Camera lens, 12 elements, 20.62 mm, f/1.29

- lens: US10191253B2/example-10
- source: US10191253B2
- example: Example 10, TABLE-US-00010 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 20.62
- f_number: 1.29
- half_field_deg: 31.16
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by OLYMPUS CORPRATION from the patent "Single focus optical system and optical
apparatus using the same". It has 12 elements and 4 aspheric surfaces. The focal length is 20.62 mm
at f/1.29, with a half field of 31.16 degrees.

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
- Half field: 31.165 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.139 | 1.5 | 1.48749 / 70.23 | element 1 |
| 2 | 19.428 | 2.14 | air |  |
| 3 | 25.204 | 3 | 2.001 / 29.14 | element 2 |
| 4 | 30 | 0.89 | air |  |
| 5 | 32.668 | 3.89 | 2.001 / 29.14 | element 3 |
| 6 | 145.374 | 1.06 | 1.69895 / 30.13 | element 4 |
| 7 | 15.005 | 7.16 | air |  |
| 8 | -16.973 | 1.2 | 1.85478 / 24.8 | element 5 |
| 9 | 33.157 | 6.55 | 1.8044 / 39.59 | element 6 |
| 10 | -31.101 | 0.4 | air |  |
| 11 | -291.093 | 4.14 | 2.001 / 29.14 | element 7 |
| 12 | -33.778 | 0.55 | air |  |
| 13 | 31.502 | 4.59 | 1.72916 / 54.68 | element 8 |
| 14 | -2185.944 | 1.4 | air |  |
| 15 | infinity | 4.14 | air | stop |
| 16 | 228.186 | 1.2 | 1.58313 / 59.38 | element 9, asphere |
| 17 | 18.79 | 9.36 | air | asphere |
| 18 | 30.585 | 7.76 | 1.6935 / 53.21 | element 10, asphere |
| 19 | -27.119 | 2.2 | air | asphere |
| 20 | -47.315 | 1.5 | 1.85478 / 24.8 | element 11 |
| 21 | 25.46 | 5.95 | 1.72916 / 54.68 | element 12 |
| 22 | -38.878 | 13.73 | air |  |
| 23 | infinity | 2.66 | 1.51633 / 64.14 |  |
| 24 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 16 | 0 | -3.19803E-05 | 2.26858E-07 | -5.60129E-10 |
| 17 | 0 | -3.67839E-05 | 2.04164E-07 | -5.35483E-10 |
| 18 | 0 | -5.17599E-06 | -6.11069E-09 | -2.12624E-11 |
| 19 | 0 | 1.87622E-05 | -1.76699E-08 | -1.41729E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20.62 | mm | 0.0825 | printed | TABLE-US-00010 or the text next to it |
| ih | image height of the chief ray, magnitude | 31.165 deg | 11.15 | mm | 0.223 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
