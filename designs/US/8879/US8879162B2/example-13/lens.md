# Zoom lens, 6 elements, 5.11 to 19.62 mm, f/3.3 to 6.71

- lens: US8879162B2/example-13
- source: US8879162B2
- example: Example 13, TABLE-US-00015 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.11 to 19.62
- f_number: 3.3 to 6.71
- half_field_deg: 40.55 to 10.83
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 6 elements and 9 aspheric surfaces. The focal length is 5.11 to 19.62 mm at f/3.3
to 6.71, with a half field of 40.55 to 10.83 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 |
|---|---|---|---|---|---|
| 1 | 5.11 | 3.3 | 40.545 | 12.95 | 8.22 |
| 2 | 9.75 | 4.38 | 21.535 | 5 | 12.17 |
| 3 | 19.62 | 6.71 | 10.83 | 0.6 | 20.57 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -38.547 | 0.91 | 1.53071 / 55.69 | element 1, asphere |
| 2 | 3.422 | 1.5 | air | asphere |
| 3 | 6.24 | 1.7 | 1.63493 / 23.9 | element 2, asphere |
| 4 | 14 | d4 | air | asphere |
| 5 | infinity | 0 | air | stop |
| 6 | 3.373 | 1.69 | 1.497 / 81.54 | element 3, asphere |
| 7 | -10.068 | 0.1 | air | asphere |
| 8 | -10.093 | 1 | 1.68893 / 31.07 | element 4, asphere |
| 9 | -15.326 | 0.8 | 1.68893 / 31.07 | element 5 |
| 10 | 29.986 | d10 | air | asphere |
| 11 | -20 | 0.6 | 1.51633 / 64.14 | element 6, asphere |
| 12 | -20 | 0.8 | air |  |
| 13 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 14 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -3.49485E-04 | 2.80163E-05 | -8.56328E-07 | 1.08692E-08 |
| 2 | -0.358 | -2.13783E-03 | 6.24157E-05 | -7.24182E-06 | 0 |
| 3 | 0 | -1E-03 | 0 | 0 | 0 |
| 4 | 0 | -6.99283E-04 | -7.49884E-05 | 1.02604E-05 | -4.49273E-07 |
| 6 | -0.474 | 1.26305E-03 | -7.10318E-05 | 8.29015E-06 | 0 |
| 7 | 0 | 2.85991E-03 | 2.04558E-04 | -4.03691E-05 | 0 |
| 8 | 0 | 3.93695E-03 | 4.07276E-04 | -5.51515E-05 | 0 |
| 10 | 0 | 6.87412E-03 | 4.78596E-04 | 7.71144E-05 | 0 |
| 11 | 0 | -1.19853E-03 | 3.9045E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.11 | mm | 0.0204 | printed | TABLE-US-00015 or the text next to it |
| f_2 | focal length | position 2 | 9.75 | mm | 0.039 | printed | TABLE-US-00015 or the text next to it |
| f_3 | focal length | position 3 | 19.62 | mm | 0.0785 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
