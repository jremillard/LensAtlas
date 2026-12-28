# Camera lens, 14 elements, 17.68 mm, f/1.48

- lens: US10254509B2/example-3
- source: US10254509B2
- example: Example 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 17.68
- f_number: 1.48
- half_field_deg: 31.23
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by OLYMPUS CORPORATION from the patent "Image pickup lens". It has 14 elements and 7
aspheric surfaces. The focal length is 17.68 mm at f/1.48, with a half field of 31.23 degrees.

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
- Half field: 31.235 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.998 | 1.03 | 1.48749 / 70.23 | element 1 |
| 2 | 11.895 | 5.12 | air |  |
| 3 | 163.222 | 1.03 | 1.437 / 95.1 | element 2 |
| 4 | 16.195 | 1.8 | air | asphere |
| 5 | 77.676 | 2.14 | 1.92119 / 23.96 | element 3 |
| 6 | -42.46 | 0.77 | 1.59282 / 68.63 | element 4 |
| 7 | -74.286 | 4.87 | air |  |
| 8 | -17.253 | 0.77 | 1.85478 / 24.8 | element 5 |
| 9 | 72.825 | 0.1 | air |  |
| 10 | 23.805 | 5.27 | 1.864 / 40.58 | element 6, asphere |
| 11 | -19.36 | 5.73 | air |  |
| 12 | infinity | 0.77 | air | stop |
| 13 | 95.001 | 4.54 | 1.497 / 81.61 | element 7 |
| 14 | -12.136 | 0.77 | 1.85478 / 24.8 | element 8 |
| 15 | 52.81 | 2.2 | air |  |
| 16 | -30.093 | 3.03 | 1.94595 / 17.98 | element 9 |
| 17 | -16.455 | 2.16 | air |  |
| 18 | 16.732 | 6.22 | 1.53071 / 55.69 | element 10, asphere |
| 19 | -31.667 | 1.03 | air | asphere |
| 20 | -60.227 | 1.62 | 1.437 / 95.1 | element 11, asphere |
| 21 | -23.596 | 0.1 | air | asphere |
| 22 | 16.231 | 0.77 | 1.85478 / 24.8 | element 12 |
| 23 | 10.709 | 6.19 | air |  |
| 24 | -14.673 | 0.77 | 1.63493 / 23.9 | element 13, asphere |
| 25 | -105.042 | 0.1 | air |  |
| 26 | 29.981 | 2.17 | 1.92119 / 23.96 | element 14 |
| 27 | 202.084 | 6.68 | air |  |
| 28 | infinity | 1.29 | 1.51633 / 64.14 |  |
| 29 | infinity | 0.52 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | -8.34093E-05 | -6.20387E-08 | -4.23301E-10 |
| 10 | 0 | -7.0487E-05 | 1.40262E-07 | -1.76556E-10 |
| 18 | 0 | -4.55007E-05 | -1.11937E-07 | -4.02141E-11 |
| 19 | 0 | -6.38745E-06 | -1.48035E-07 | 4.93907E-10 |
| 20 | 0 | 1.36359E-06 | -1.67564E-07 | -6.88791E-10 |
| 21 | 0 | 1.42209E-07 | 1.80304E-07 | -1.51942E-09 |
| 24 | 0 | -6.55334E-05 | 1.8134E-07 | -2.73155E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.68 | mm | 0.0707 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 31.235 deg | 11.15 | mm | 0.223 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
