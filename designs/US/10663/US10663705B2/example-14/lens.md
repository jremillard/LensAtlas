# Camera lens, 14 elements, 14.43 mm, f/1.42

- lens: US10663705B2/example-14
- source: US10663705B2
- example: Example 14, TABLE-US-00014 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.43
- f_number: 1.42
- half_field_deg: 41.51
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by OLYMPUS CORPORATION from the patent "Single-focus optical system and optical
apparatus using the same". It has 14 elements and 4 aspheric surfaces. The focal length is 14.43 mm
at f/1.42, with a half field of 41.51 degrees.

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
- Half field: 41.505 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45 | 1.5 | 1.48749 / 70.23 | element 1 |
| 2 | 17 | 4 | air |  |
| 3 | 25.869 | 1.5 | 1.497 / 81.61 | element 2, asphere |
| 4 | 14.487 | 7.83 | air | asphere |
| 5 | 37.032 | 3.88 | 2.001 / 29.14 | element 3 |
| 6 | -88.764 | 1 | 1.72916 / 54.68 | element 4 |
| 7 | 23.657 | 5.07 | air |  |
| 8 | -14.752 | 1.2 | 1.85478 / 24.8 | element 5 |
| 9 | -1625.256 | 4.56 | 1.72916 / 54.68 | element 6 |
| 10 | -21.24 | 0.4 | air |  |
| 11 | 267.339 | 4.29 | 2.001 / 29.14 | element 7 |
| 12 | -30.803 | 0.4 | air |  |
| 13 | 32.576 | 5.66 | 1.72916 / 54.68 | element 8 |
| 14 | -29.862 | 1.2 | 2.001 / 29.14 | element 9 |
| 15 | -149.921 | 1 | air |  |
| 16 | infinity | 4.1 | air | stop |
| 17 | 75.163 | 1.2 | 1.88202 / 37.22 | element 10, asphere |
| 18 | 17.953 | 8.46 | air | asphere |
| 19 | 290.903 | 5.96 | 1.72916 / 54.68 | element 11 |
| 20 | -17.556 | 1 | air |  |
| 21 | -17.137 | 1 | 1.84666 / 23.78 | element 12 |
| 22 | -25.469 | 2.1 | air |  |
| 23 | 39.348 | 4.83 | 1.72916 / 54.68 | element 13 |
| 24 | -40.934 | 1 | 1.84666 / 23.78 | element 14 |
| 25 | -132.577 | 11 | air |  |
| 26 | infinity | 4 | 1.51633 / 64.14 |  |
| 27 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -2.16977E-05 | 4.90705E-08 | 8.33904E-11 |
| 4 | 0 | -3.93825E-05 | 1.9426E-08 | -2.98886E-10 |
| 17 | 0 | -1.27936E-04 | 1.06204E-06 | -4.99338E-09 |
| 18 | 0.906 | -1.47742E-04 | 9.31301E-07 | -5.48604E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.43 | mm | 0.0577 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
