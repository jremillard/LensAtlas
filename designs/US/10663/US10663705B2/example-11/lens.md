# Camera lens, 13 elements, 14.43 mm, f/1.4

- lens: US10663705B2/example-11
- source: US10663705B2
- example: Example 11, TABLE-US-00011 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.43
- f_number: 1.4
- half_field_deg: 41.46
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by OLYMPUS CORPORATION from the patent "Single-focus optical system and optical
apparatus using the same". It has 13 elements and 6 aspheric surfaces. The focal length is 14.43 mm
at f/1.4, with a half field of 41.46 degrees.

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
- Half field: 41.46 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45 | 1.5 | 1.48749 / 70.23 | element 1 |
| 2 | 17 | 4 | air |  |
| 3 | 20.802 | 1.5 | 1.497 / 81.61 | element 2, asphere |
| 4 | 13.402 | 4.91 | air | asphere |
| 5 | 37.068 | 5.17 | 2.001 / 29.14 | element 3 |
| 6 | -39.405 | 1.04 | 1.72916 / 54.68 | element 4 |
| 7 | 18.277 | 5.82 | air |  |
| 8 | -13.946 | 1.2 | 1.85478 / 24.8 | element 5 |
| 9 | 56.512 | 5.37 | 1.72916 / 54.68 | element 6 |
| 10 | -22.225 | 0.4 | air |  |
| 11 | 260.055 | 4.5 | 2.001 / 29.14 | element 7 |
| 12 | -28.48 | 0.4 | air |  |
| 13 | 38.666 | 5.75 | 1.72916 / 54.68 | element 8 |
| 14 | -27.911 | 1.2 | 2.001 / 29.14 | element 9 |
| 15 | -110.215 | 1 | air |  |
| 16 | infinity | 4.1 | air | stop |
| 17 | 51.126 | 1.2 | 1.88202 / 37.22 | element 10, asphere |
| 18 | 20.989 | 10.16 | air | asphere |
| 19 | 39.897 | 7.31 | 1.497 / 81.61 | element 11, asphere |
| 20 | -17.627 | 0.2 | air | asphere |
| 21 | -24.28 | 1 | 1.84666 / 23.78 | element 12 |
| 22 | -40.202 | 2.1 | air |  |
| 23 | 42.775 | 3.33 | 1.72916 / 54.68 | element 13 |
| 24 | -701.792 | 11 | air |  |
| 25 | infinity | 4 | 1.51633 / 64.14 |  |
| 26 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 9.08846E-05 | -6.3923E-07 | 1.13258E-09 |
| 4 | 0 | 9.92883E-05 | -6.83159E-07 | -4.3242E-10 |
| 17 | 0 | -8.41322E-06 | 1.44375E-07 | -3.49169E-10 |
| 18 | 0 | -6.1447E-06 | 1.2223E-07 | 3.8484E-12 |
| 19 | 0 | 3.94883E-07 | 1.27238E-08 | -1.35175E-10 |
| 20 | 0 | 2.80722E-05 | 1.95944E-08 | -4.00034E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.43 | mm | 0.0577 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
