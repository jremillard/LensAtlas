# Camera lens, 13 elements, 16.66 mm, f/1.42

- lens: US10663705B2/example-6
- source: US10663705B2
- example: Example 6, TABLE-US-00006 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.66
- f_number: 1.42
- half_field_deg: 35.02
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by OLYMPUS CORPORATION from the patent "Single-focus optical system and optical
apparatus using the same". It has 13 elements and 5 aspheric surfaces. The focal length is 16.66 mm
at f/1.42, with a half field of 35.02 degrees.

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
- Half field: 35.015 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55 | 1.5 | 1.51633 / 64.14 | element 1, asphere |
| 2 | 15.866 | 6.97 | air | asphere |
| 3 | 28.845 | 4.31 | 1.84666 / 23.78 | element 2 |
| 4 | 107.478 | 1.2 | 1.437 / 95 | element 3 |
| 5 | 18.949 | 14.69 | air |  |
| 6 | -18.993 | 3 | 1.48749 / 70.23 | element 4 |
| 7 | -21.079 | 3.58 | 1.59551 / 39.24 | element 5 |
| 8 | 25 | 4.98 | 1.618 / 63.33 | element 6 |
| 9 | -108.625 | 1.1 | air |  |
| 10 | infinity | 1.4 | air | stop |
| 11 | 34.431 | 5.13 | 1.7432 / 49.34 | element 7, asphere |
| 12 | -58.517 | 0.2 | air | asphere |
| 13 | 120.039 | 5.09 | 1.437 / 95 | element 8 |
| 14 | -34.477 | 0.4 | air |  |
| 15 | 60.59 | 1.2 | 1.85478 / 24.8 | element 9 |
| 16 | 21.916 | 3 | 1.72916 / 54.68 | element 10 |
| 17 | 21.005 | 6.28 | air |  |
| 18 | 26.689 | 5.5 | 1.79952 / 42.22 | element 11 |
| 19 | 832.96 | 2.6 | air |  |
| 20 | 42.13 | 1.2 | 1.84666 / 23.78 | element 12 |
| 21 | 26.461 | 3.62 | air |  |
| 22 | 149.304 | 2.95 | 1.85135 / 40.1 | element 13 |
| 23 | -67.374 | 15.24 | air | asphere |
| 24 | infinity | 4 | 1.51633 / 64.14 |  |
| 25 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.50334E-06 | 2.70556E-11 | 0 | 0 |
| 2 | -0.411 | 1.28017E-06 | 4.80963E-09 | 0 | 0 |
| 11 | 0 | -4.87988E-06 | 1.17476E-08 | -6.75147E-12 | 0 |
| 12 | 0 | 1.59393E-05 | 8.2811E-09 | 2.14937E-12 | 0 |
| 23 | 0 | 8.94284E-06 | -9.84673E-09 | 1.433E-10 | -1.25485E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.66 | mm | 0.0666 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
