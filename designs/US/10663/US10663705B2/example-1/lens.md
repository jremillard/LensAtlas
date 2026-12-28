# Wide-angle lens, 12 elements, 11.81 mm, f/1.28

- lens: US10663705B2/example-1
- source: US10663705B2
- example: Example 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11.81
- f_number: 1.28
- half_field_deg: 45.31
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Single-focus optical system and optical
apparatus using the same". It has 12 elements and 6 aspheric surfaces. The focal length is 11.81 mm
at f/1.28, with a half field of 45.31 degrees.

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
- Half field: 45.315 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 68.633 | 1.5 | 1.48749 / 70.23 | element 1 |
| 2 | 20.456 | 5.09 | air |  |
| 3 | 25.251 | 1.5 | 1.497 / 81.61 | element 2, asphere |
| 4 | 13.822 | 4 | air | asphere |
| 5 | 28.857 | 5.26 | 1.85478 / 24.8 | element 3 |
| 6 | 124.136 | 1.2 | 1.437 / 95 | element 4 |
| 7 | 17 | 18.34 | air |  |
| 8 | -16.803 | 1.2 | 1.60562 / 43.7 | element 5 |
| 9 | 28.758 | 4.83 | 1.603 / 65.44 | element 6 |
| 10 | -50.74 | 1.1 | air |  |
| 11 | infinity | 1.5 | air | stop |
| 12 | 41.636 | 5.17 | 1.7432 / 49.34 | element 7, asphere |
| 13 | -32.375 | 0.2 | air | asphere |
| 14 | 47.229 | 5.98 | 1.437 / 95 | element 8 |
| 15 | -30.189 | 0.61 | air |  |
| 16 | 11751.918 | 1.2 | 1.85478 / 24.8 | element 9 |
| 17 | 24.912 | 4.86 | air |  |
| 18 | 33.059 | 5.5 | 1.79952 / 42.22 | element 10 |
| 19 | -87.841 | 2.74 | air |  |
| 20 | 57.438 | 2.5 | 1.91082 / 35.25 | element 11 |
| 21 | 27.174 | 3.36 | air |  |
| 22 | 88.944 | 3.85 | 1.7432 / 49.34 | element 12, asphere |
| 23 | -42.968 | 11.68 | air | asphere |
| 24 | infinity | 4 | 1.51633 / 64.14 |  |
| 25 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -1.29223E-05 | -9.69874E-09 | 0 |
| 4 | -1.465 | 2.42723E-05 | -6.4453E-08 | 0 |
| 12 | 0 | -1.11398E-05 | 2.53854E-08 | 0 |
| 13 | 0 | 2.02171E-05 | 7.7679E-09 | 7.28212E-11 |
| 22 | 0 | -5.66065E-06 | -7.20694E-08 | -1.81582E-10 |
| 23 | 0 | 1.43073E-05 | -9.1537E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.81 | mm | 0.0472 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
