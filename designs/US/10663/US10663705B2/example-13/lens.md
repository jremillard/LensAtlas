# Camera lens, 13 elements, 14.43 mm, f/1.42

- lens: US10663705B2/example-13
- source: US10663705B2
- example: Example 13, TABLE-US-00013 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.43
- f_number: 1.42
- half_field_deg: 41.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by OLYMPUS CORPORATION from the patent "Single-focus optical system and optical
apparatus using the same". It has 13 elements and 4 aspheric surfaces. The focal length is 14.43 mm
at f/1.42, with a half field of 41.5 degrees.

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
- Half field: 41.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.393 | 1.5 | 1.48749 / 70.23 | element 1 |
| 2 | 17 | 4 | air |  |
| 3 | 29.854 | 1.5 | 1.497 / 81.61 | element 2, asphere |
| 4 | 15.05 | 5.3 | air | asphere |
| 5 | 26.142 | 5.48 | 2.001 / 29.14 | element 3 |
| 6 | -57.508 | 1 | 1.72916 / 54.68 | element 4 |
| 7 | 18.187 | 8.78 | air |  |
| 8 | -17.166 | 1.2 | 1.85478 / 24.8 | element 5 |
| 9 | 40.532 | 5.69 | 1.72916 / 54.68 | element 6 |
| 10 | -24.507 | 0.4 | air |  |
| 11 | 87.779 | 4.9 | 2.001 / 29.14 | element 7 |
| 12 | -32.145 | 0.4 | air |  |
| 13 | 37.708 | 5.99 | 1.72916 / 54.68 | element 8 |
| 14 | -23.914 | 1.2 | 2.001 / 29.14 | element 9 |
| 15 | -337.234 | 1 | air |  |
| 16 | infinity | 4.1 | air | stop |
| 17 | 57.399 | 1.2 | 1.9027 / 31 | element 10, asphere |
| 18 | 19.133 | 8.39 | air | asphere |
| 19 | 244.887 | 3.72 | 1.603 / 65.44 | element 11 |
| 20 | -33.663 | 0.2 | air |  |
| 21 | 72.29 | 3.02 | 1.497 / 81.61 | element 12 |
| 22 | -49.74 | 2.1 | air |  |
| 23 | 55.596 | 2.09 | 1.618 / 63.4 | element 13 |
| 24 | 202.632 | 11 | air |  |
| 25 | infinity | 4 | 1.51633 / 64.14 |  |
| 26 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 1.54005E-05 | -1.04347E-07 | 1.95885E-10 |
| 4 | 0 | 6.23139E-06 | -7.93262E-08 | -4.84356E-10 |
| 17 | 0 | -6.71946E-05 | 4.85285E-07 | -1.88865E-09 |
| 18 | 0 | -6.450306E-05 | 4.03838E-07 | -1.69636E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.43 | mm | 0.0577 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
