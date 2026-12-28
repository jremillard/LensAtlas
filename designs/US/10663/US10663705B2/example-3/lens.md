# Camera lens, 12 elements, 16.66 mm, f/1.42

- lens: US10663705B2/example-3
- source: US10663705B2
- example: Example 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.66
- f_number: 1.42
- half_field_deg: 35
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by OLYMPUS CORPORATION from the patent "Single-focus optical system and optical
apparatus using the same". It has 12 elements and 4 aspheric surfaces. The focal length is 16.66 mm
at f/1.42, with a half field of 35 degrees.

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
- Half field: 35.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.316 | 1.5 | 1.51633 / 64.14 | element 1 |
| 2 | 15 | 8.82 | air | asphere |
| 3 | 46.333 | 4.65 | 1.84666 / 23.78 | element 2 |
| 4 | -78.364 | 1.24 | 1.437 / 95 | element 3 |
| 5 | 17 | 10.34 | air |  |
| 6 | -17.875 | 2.1 | 1.59551 / 39.24 | element 4 |
| 7 | 25 | 5.87 | 1.618 / 63.33 | element 5 |
| 8 | -46.136 | 1.1 | air |  |
| 9 | infinity | 1.4 | air | stop |
| 10 | 37.313 | 6.31 | 1.7432 / 49.34 | element 6, asphere |
| 11 | -37.245 | 0.2 | air | asphere |
| 12 | 49.882 | 6.77 | 1.437 / 95 | element 7 |
| 13 | -33.353 | 2.07 | air |  |
| 14 | -295.867 | 1.2 | 1.85478 / 24.8 | element 8 |
| 15 | 21.368 | 8.35 | air |  |
| 16 | 33.561 | 5.5 | 1.79952 / 42.22 | element 9 |
| 17 | -217.693 | 2.6 | air |  |
| 18 | 119.921 | 2 | 1.883 / 40.76 | element 10 |
| 19 | 63.052 | 3.18 | air |  |
| 20 | -109.338 | 3 | 1.51633 / 64.14 | element 11 |
| 21 | -32.214 | 3.67 | air | asphere |
| 22 | 31.684 | 3 | 1.883 / 40.76 | element 12 |
| 23 | 45.758 | 10.26 | air |  |
| 24 | infinity | 4 | 1.51633 / 64.14 |  |
| 25 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -0.32 | 1.54598E-07 | -7.63147E-09 | 0 |
| 10 | 0 | -7.99511E-06 | 9.67542E-09 | 0 |
| 11 | 0 | 1.31647E-05 | 4.53645E-09 | 3.39285E-11 |
| 21 | 0 | 1.49626E-05 | 8.34024E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.66 | mm | 0.0666 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
