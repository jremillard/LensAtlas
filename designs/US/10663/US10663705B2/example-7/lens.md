# Camera lens, 12 elements, 16.66 mm, f/1.46

- lens: US10663705B2/example-7
- source: US10663705B2
- example: Example 7, TABLE-US-00007 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.66
- f_number: 1.46
- half_field_deg: 35.05
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by OLYMPUS CORPORATION from the patent "Single-focus optical system and optical
apparatus using the same". It has 12 elements and 5 aspheric surfaces. The focal length is 16.66 mm
at f/1.46, with a half field of 35.05 degrees.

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
- Half field: 35.045 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55 | 1.5 | 1.51633 / 64.14 | element 1, asphere |
| 2 | 16.125 | 6.97 | air | asphere |
| 3 | 29.591 | 4.37 | 1.84666 / 23.78 | element 2 |
| 4 | 103.166 | 1.2 | 1.437 / 95 | element 3 |
| 5 | 19.711 | 15.57 | air |  |
| 6 | -16.595 | 4.1 | 1.59551 / 39.24 | element 4 |
| 7 | 37.147 | 6.02 | 1.618 / 63.33 | element 5 |
| 8 | -57.498 | 1.1 | air |  |
| 9 | infinity | 1.4 | air | stop |
| 10 | 41.78 | 4.79 | 1.80139 / 45.46 | element 6, asphere |
| 11 | -54.286 | 0.2 | air | asphere |
| 12 | 164.256 | 1.5 | 1.85478 / 24.8 | element 7 |
| 13 | 83.954 | 4.44 | 1.497 / 81.61 | element 8 |
| 14 | -35.424 | 0.73 | air |  |
| 15 | 71.58 | 1.2 | 1.85478 / 24.8 | element 9 |
| 16 | 23.525 | 6.27 | air |  |
| 17 | 28.159 | 5.5 | 1.79952 / 42.22 | element 10 |
| 18 | 1984.563 | 2.6 | air |  |
| 19 | 43.251 | 1.2 | 1.84666 / 23.78 | element 11 |
| 20 | 26.498 | 5.57 | air |  |
| 21 | 81.401 | 3.13 | 1.85135 / 40.1 | element 12 |
| 22 | -97.149 | 15.78 | air | asphere |
| 23 | infinity | 4 | 1.51633 / 64.14 |  |
| 24 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -5.11598E-08 | 1.3622E-09 | 0 | 0 |
| 2 | -0.61 | 4.85768E-06 | 1.05229E-08 | 0 | 0 |
| 10 | 0 | -3.02186E-06 | 9.47984E-09 | -1.70103E-12 | 0 |
| 11 | 0 | 1.40851E-05 | 4.65529E-09 | 7.42704E-12 | 0 |
| 22 | 0 | 6.29976E-06 | -4.34187E-09 | 9.6135E-11 | -6.34737E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.66 | mm | 0.0666 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
