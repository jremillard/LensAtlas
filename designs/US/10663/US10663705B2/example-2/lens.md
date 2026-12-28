# Camera lens, 13 elements, 12.24 mm, f/1.29

- lens: US10663705B2/example-2
- source: US10663705B2
- example: Example 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.24
- f_number: 1.29
- half_field_deg: 44.24
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by OLYMPUS CORPORATION from the patent "Single-focus optical system and optical
apparatus using the same". It has 13 elements and 6 aspheric surfaces. The focal length is 12.24 mm
at f/1.29, with a half field of 44.24 degrees.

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
- Half field: 44.245 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.851 | 1.5 | 1.48749 / 70.23 | element 1 |
| 2 | 20.176 | 4.5 | air |  |
| 3 | 22.73 | 1.5 | 1.497 / 81.61 | element 2, asphere |
| 4 | 13.136 | 4 | air | asphere |
| 5 | 23.624 | 5.1 | 1.85478 / 24.8 | element 3 |
| 6 | 57.035 | 1.21 | 1.437 / 95 | element 4 |
| 7 | 17.122 | 18 | air |  |
| 8 | -17.661 | 1.2 | 1.65412 / 39.68 | element 5 |
| 9 | 22.589 | 1 | 1.63387 / 23.37 | element 6 |
| 10 | 26.594 | 4.54 | 1.603 / 65.44 | element 7 |
| 11 | -89.737 | 1.1 | air |  |
| 12 | infinity | 1.5 | air | stop |
| 13 | 35.46 | 5.66 | 1.7432 / 49.34 | element 8, asphere |
| 14 | -31.356 | 0.2 | air | asphere |
| 15 | 49.448 | 6.38 | 1.437 / 95 | element 9 |
| 16 | -29.19 | 0.94 | air |  |
| 17 | 507.132 | 1.2 | 1.85478 / 24.8 | element 10 |
| 18 | 23.2 | 4.84 | air |  |
| 19 | 31.139 | 5.5 | 1.79952 / 42.22 | element 11 |
| 20 | -91.759 | 2.67 | air |  |
| 21 | 54.909 | 2.41 | 1.91082 / 35.25 | element 12 |
| 22 | 29.219 | 2.95 | air |  |
| 23 | 63.079 | 3.68 | 1.7432 / 49.34 | element 13, asphere |
| 24 | -74.437 | 11.55 | air | asphere |
| 25 | infinity | 4 | 1.51633 / 64.14 |  |
| 26 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -9.78455E-06 | -1.2858E-08 | 0 |
| 4 | -0.993 | 1.16198E-05 | -2.84717E-08 | 0 |
| 13 | 0 | -1.50718E-05 | 2.77101E-08 | 0 |
| 14 | 0 | 2.14724E-05 | 3.69792E-09 | 8.79712E-11 |
| 23 | 0 | 2.53647E-05 | 9.99169E-08 | -1.35395E-10 |
| 24 | 0 | 4.50034E-05 | 1.14644E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.24 | mm | 0.049 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
