# Camera lens, 13 elements, 11.95 mm, f/1.28

- lens: US10663705B2/example-8
- source: US10663705B2
- example: Example 8, TABLE-US-00008 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11.95
- f_number: 1.28
- half_field_deg: 44.87
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by OLYMPUS CORPORATION from the patent "Single-focus optical system and optical
apparatus using the same". It has 13 elements and 6 aspheric surfaces. The focal length is 11.95 mm
at f/1.28, with a half field of 44.87 degrees.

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
- Half field: 44.865 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65 | 1.5 | 1.48749 / 70.23 | element 1 |
| 2 | 20.352 | 4.18 | air |  |
| 3 | 22.897 | 1.5 | 1.497 / 81.61 | element 2, asphere |
| 4 | 13.436 | 4 | air | asphere |
| 5 | 26.35 | 5.03 | 1.85478 / 24.8 | element 3 |
| 6 | 76.295 | 1.2 | 1.437 / 95 | element 4 |
| 7 | 17 | 15.18 | air |  |
| 8 | -15.995 | 3 | 1.48749 / 70.23 | element 5 |
| 9 | -14.283 | 1.2 | 1.64475 / 33.54 | element 6 |
| 10 | 85.276 | 3.27 | 1.84666 / 23.88 | element 7 |
| 11 | -213.311 | 1.1 | air |  |
| 12 | infinity | 1.5 | air | stop |
| 13 | 45.405 | 5.56 | 1.7432 / 49.34 | element 8, asphere |
| 14 | -25.578 | 0.2 | air | asphere |
| 15 | 50.511 | 7.22 | 1.437 / 95 | element 9 |
| 16 | -23.847 | 0.86 | air |  |
| 17 | -135.825 | 1.2 | 1.85478 / 24.8 | element 10 |
| 18 | 29.364 | 4.72 | air |  |
| 19 | 36.457 | 5.5 | 1.79952 / 42.22 | element 11 |
| 20 | -77.603 | 2.64 | air |  |
| 21 | 58.885 | 1.69 | 1.91082 / 35.25 | element 12 |
| 22 | 27.913 | 4.71 | air |  |
| 23 | 38.651 | 5.51 | 1.7432 / 49.34 | element 13, asphere |
| 24 | -76.495 | 10.67 | air | asphere |
| 25 | infinity | 4 | 1.51633 / 64.1 |  |
| 26 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -8.67381E-06 | -1.52838E-08 | 0 |
| 4 | -1.73 | 4.50965E-05 | -9.37725E-08 | 0 |
| 13 | 0 | -1.81144E-05 | 5.36818E-08 | 0 |
| 14 | 0 | 2.39398E-05 | 1.85863E-08 | 2.49805E-10 |
| 23 | 0 | 1.79461E-05 | 2.84439E-08 | -2.73318E-11 |
| 24 | 0 | 3.73837E-05 | 2.54385E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.95 | mm | 0.0478 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
