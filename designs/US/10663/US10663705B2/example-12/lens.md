# Camera lens, 13 elements, 14.43 mm, f/1.41

- lens: US10663705B2/example-12
- source: US10663705B2
- example: Example 12, TABLE-US-00012 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.43
- f_number: 1.41
- half_field_deg: 41.47
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by OLYMPUS CORPORATION from the patent "Single-focus optical system and optical
apparatus using the same". It has 13 elements and 6 aspheric surfaces. The focal length is 14.43 mm
at f/1.41, with a half field of 41.47 degrees.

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
- Half field: 41.465 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.189 | 1.5 | 1.48749 / 70.23 | element 1 |
| 2 | 17.473 | 4 | air |  |
| 3 | 26.555 | 1.5 | 1.497 / 81.61 | element 2, asphere |
| 4 | 15.21 | 3.35 | air | asphere |
| 5 | 30.129 | 5.81 | 2.001 / 29.14 | element 3 |
| 6 | -44.429 | 1.07 | 1.72916 / 54.68 | element 4 |
| 7 | 17.095 | 6.03 | air |  |
| 8 | -15.452 | 1.2 | 1.85478 / 24.8 | element 5 |
| 9 | 56.088 | 5.72 | 1.72916 / 54.68 | element 6 |
| 10 | -23.325 | 0.4 | air |  |
| 11 | 118.596 | 5.56 | 2.001 / 29.14 | element 7 |
| 12 | -33.444 | 1.98 | air |  |
| 13 | 39.762 | 5.92 | 1.72916 / 54.68 | element 8 |
| 14 | -23.721 | 1.2 | 2.001 / 29.14 | element 9 |
| 15 | -99.801 | 1 | air |  |
| 16 | infinity | 4.16 | air | stop |
| 17 | 140.297 | 1.2 | 1.9027 / 31 | element 10, asphere |
| 18 | 24.809 | 8.91 | air | asphere |
| 19 | 106.523 | 2.92 | 1.59201 / 67.02 | element 11, asphere |
| 20 | -47.722 | 0.2 | air | asphere |
| 21 | 42.783 | 5.04 | 1.497 / 81.61 | element 12 |
| 22 | -22.9 | 2.26 | air |  |
| 23 | -103.544 | 2.21 | 1.84666 / 23.78 | element 13 |
| 24 | -205.872 | 11.01 | air |  |
| 25 | infinity | 4 | 1.51633 / 64.14 |  |
| 26 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 9.40184E-06 | -1.98217E-07 | 3.31395E-10 |
| 4 | 0 | 3.4091E-06 | -2.73377E-07 | -2.15265E-10 |
| 17 | 0 | -1.24456E-05 | 2.39814E-07 | -3.03332E-10 |
| 18 | 0 | -1.01208E-05 | 2.14397E-07 | 4.79603E-11 |
| 19 | 0 | 2.52849E-05 | 7.79603E-09 | -3.47965E-10 |
| 20 | 0 | 4.88603E-05 | 9.22061E-08 | -4.91683E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.43 | mm | 0.0577 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
