# Camera lens, 11 elements, 16.66 mm, f/1.43

- lens: US10663705B2/example-5
- source: US10663705B2
- example: Example 5, TABLE-US-00005 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.66
- f_number: 1.43
- half_field_deg: 35.03
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by OLYMPUS CORPORATION from the patent "Single-focus optical system and optical
apparatus using the same". It has 11 elements and 5 aspheric surfaces. The focal length is 16.66 mm
at f/1.43, with a half field of 35.03 degrees.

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
- Half field: 35.035 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55 | 1.5 | 1.51633 / 64.14 | element 1, asphere |
| 2 | 16.152 | 6.97 | air | asphere |
| 3 | 29.296 | 4.07 | 1.84666 / 23.78 | element 2 |
| 4 | 101.854 | 1.2 | 1.437 / 95 | element 3 |
| 5 | 19.616 | 15.89 | air |  |
| 6 | -17.432 | 4.87 | 1.59551 / 39.24 | element 4 |
| 7 | 25 | 5.57 | 1.618 / 63.33 | element 5 |
| 8 | -92.125 | 1.1 | air |  |
| 9 | infinity | 1.4 | air | stop |
| 10 | 37.422 | 5.35 | 1.7432 / 49.34 | element 6, asphere |
| 11 | -48.463 | 0.2 | air | asphere |
| 12 | 97.641 | 5.22 | 1.437 / 95 | element 7 |
| 13 | -36.29 | 1.06 | air |  |
| 14 | 67.175 | 1.2 | 1.85478 / 24.8 | element 8 |
| 15 | 22.469 | 6.38 | air |  |
| 16 | 27.99 | 5.5 | 1.79952 / 42.22 | element 9 |
| 17 | 1083.136 | 2.64 | air |  |
| 18 | 42.272 | 1.2 | 1.84666 / 23.78 | element 10 |
| 19 | 26.765 | 4.83 | air |  |
| 20 | 108.668 | 2.99 | 1.85135 / 40.1 | element 11 |
| 21 | -83.062 | 16 | air | asphere |
| 22 | infinity | 4 | 1.51633 / 64.14 |  |
| 23 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 2.05263E-07 | 1.50467E-09 | 0 | 0 |
| 2 | -0.478 | 1.44855E-06 | 4.07338E-09 | 0 | 0 |
| 10 | 0 | -6.18215E-06 | 1.05767E-08 | -1.01733E-12 | 0 |
| 11 | 0 | 1.41829E-05 | 4.00552E-09 | 1.28494E-11 | 0 |
| 21 | 0 | 6.95815E-06 | -7.2739E-09 | 1.20429E-10 | -1.47139E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.66 | mm | 0.0666 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
