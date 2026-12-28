# Camera lens, 13 elements, 14.43 mm, f/1.29

- lens: US9958653B2/example-15
- source: US9958653B2
- example: Example 15, TABLE-US-00015 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.43
- f_number: 1.29
- half_field_deg: 41.45
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by OLYMPUS CORPORATION from the patent "Imaging optical system and optical apparatus
including the same". It has 13 elements and 6 aspheric surfaces. The focal length is 14.43 mm at
f/1.29, with a half field of 41.45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.45 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.248 | 1.5 | 1.48749 / 70.23 | element 1 |
| 2 | 17 | 4 | air |  |
| 3 | 24.002 | 1.5 | 1.497 / 81.61 | element 2, asphere |
| 4 | 14.349 | 4.51 | air | asphere |
| 5 | 65.084 | 1.5 | 1.437 / 95 | element 3 |
| 6 | 22.522 | 0.81 | air |  |
| 7 | 25.834 | 5.03 | 2.001 / 29.14 | element 4 |
| 8 | -61.404 | 1 | 1.51633 / 64.14 | element 5 |
| 9 | 15.19 | 7.21 | air |  |
| 10 | -20.209 | 1.2 | 1.84666 / 23.78 | element 6 |
| 11 | 21.02 | 5.71 | 1.72916 / 54.68 | element 7 |
| 12 | -33.368 | 1.4 | air |  |
| 13 | infinity | 1 | air | stop |
| 14 | 91.934 | 5.42 | 2.001 / 29.14 | element 8 |
| 15 | -28.949 | 0.4 | air |  |
| 16 | 28.443 | 7.32 | 1.497 / 81.61 | element 9 |
| 17 | -24.446 | 1.2 | 2.001 / 29.14 | element 10 |
| 18 | -100.478 | 2.1 | air |  |
| 19 | 71.73 | 1.2 | 1.88202 / 37.22 | element 11, asphere |
| 20 | 24.866 | 8.84 | air | asphere |
| 21 | 33.158 | 6.93 | 1.59201 / 67.02 | element 12, asphere |
| 22 | -19.644 | 2.1 | air | asphere |
| 23 | -127.949 | 1.5 | 1.84666 / 23.78 | element 13 |
| 24 | 494.026 | 11.46 | air |  |
| 25 | infinity | 2.66 | 1.51633 / 64.14 |  |
| 26 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 1.15247E-05 | -2.93936E-07 | 5.98745E-10 |
| 4 | 0 | 8.69902E-06 | -3.66102E-07 | -8.05586E-11 |
| 19 | 0 | 3.09849E-05 | -7.67649E-08 | 1.52039E-10 |
| 20 | 0 | 3.80996E-05 | -5.06882E-08 | 6.7934E-11 |
| 21 | 0 | -7.46752E-06 | 2.20795E-08 | -3.76506E-12 |
| 22 | 0 | 4.26645E-05 | -4.46638E-08 | 2.07315E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.43 | mm | 0.0577 | printed | TABLE-US-00015 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.45 deg | 11.15 | mm | 0.223 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
