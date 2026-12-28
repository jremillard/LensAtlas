# Camera lens, 12 elements, 16.66 mm, f/1.44

- lens: US10663705B2/example-4
- source: US10663705B2
- example: Example 4, TABLE-US-00004 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.66
- f_number: 1.44
- half_field_deg: 35.49
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by OLYMPUS CORPORATION from the patent "Single-focus optical system and optical
apparatus using the same". It has 12 elements and 5 aspheric surfaces. The focal length is 16.66 mm
at f/1.44, with a half field of 35.49 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.49 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55 | 1.5 | 1.51633 / 64.14 | element 1 |
| 2 | 15.002 | 7 | air | asphere |
| 3 | 48.913 | 6 | 1.85478 / 24.8 | element 2 |
| 4 | -73.957 | 3.82 | 1.437 / 95 | element 3 |
| 5 | 17.004 | 9.3 | air |  |
| 6 | -17.053 | 1.2 | 1.59551 / 39.24 | element 4 |
| 7 | 30.955 | 5.62 | 1.618 / 63.33 | element 5 |
| 8 | -38.217 | 1.1 | air |  |
| 9 | infinity | 1.4 | air | stop |
| 10 | 42.692 | 5.92 | 1.7432 / 49.34 | element 6, asphere |
| 11 | -34.094 | 0.2 | air | asphere |
| 12 | 39.953 | 5.56 | 1.437 / 95 | element 7 |
| 13 | -51.816 | 1.67 | air |  |
| 14 | 619.837 | 1.2 | 1.85478 / 24.8 | element 8 |
| 15 | 21.56 | 8.95 | air |  |
| 16 | 33.102 | 5.5 | 1.79952 / 42.22 | element 9 |
| 17 | -386.731 | 3.54 | air |  |
| 18 | -178.902 | 3 | 1.88202 / 37.22 | element 10, asphere |
| 19 | -52.267 | 0.73 | air |  |
| 20 | 45.046 | 2 | 1.84666 / 23.78 | element 11 |
| 21 | 20.259 | 3.66 | air |  |
| 22 | 35 | 6 | 1.88202 / 37.22 | element 12, asphere |
| 23 | -417.07 | 10.26 | air |  |
| 24 | infinity | 4 | 1.51633 / 64.14 |  |
| 25 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | -0.331 | 2.01299E-06 | 1.26419E-09 |
| 10 | 0 | -5.11114E-06 | -4.28164E-09 |
| 11 | 0 | 9.60803E-06 | -5.34232E-09 |
| 18 | 0 | -1.63529E-05 | 1.23564E-08 |
| 22 | 0 | 1.25657E-05 | 1.00542E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.66 | mm | 0.0666 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
