# Camera lens, 16 elements, 12.24 mm, f/1.24

- lens: US10073255B2/example-1
- source: US10073255B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.24
- f_number: 1.24
- half_field_deg: 41.45
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by OLYMPUS CORPORATION from the patent "Single focal length lens and optical apparatus
using the same". It has 16 elements and 6 aspheric surfaces. The focal length is 12.24 mm at f/1.24,
with a half field of 41.45 degrees.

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
- Half field: 41.45 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.299 | 2.5 | 1.48749 / 70.23 | element 1 |
| 2 | 15.371 | 6.04 | air |  |
| 3 | 34.878 | 3 | 1.497 / 81.61 | element 2, asphere |
| 4 | 11.582 | 15.06 | air | asphere |
| 5 | -22.117 | 1.5 | 1.804 / 46.57 | element 3 |
| 6 | 312.545 | 2.5 | 1.84666 / 23.78 | element 4 |
| 7 | -62.694 | 0.2 | air |  |
| 8 | 89.489 | 6.5 | 1.65844 / 50.86 | element 5 |
| 9 | -20.41 | 1.5 | 1.69895 / 30.13 | element 6 |
| 10 | 178.097 | 3.9 | 1.43875 / 94.93 | element 7 |
| 11 | -48.985 | 1 | air |  |
| 12 | infinity | 1.25 | air | stop |
| 13 | 71.395 | 4.31 | 1.80518 / 25.42 | element 8 |
| 14 | -99.001 | 0.2 | air |  |
| 15 | 57.394 | 6.6 | 1.497 / 81.61 | element 9, asphere |
| 16 | -56.686 | 2.74 | air | asphere |
| 17 | -195.611 | 5.83 | 1.43875 / 94.93 | element 10 |
| 18 | -23.388 | 1.5 | 1.6668 / 33.05 | element 11 |
| 19 | -651.528 | 1.96 | air |  |
| 20 | -67.77 | 2 | 1.8061 / 40.88 | element 12, asphere |
| 21 | -43.92 | 0.2 | air | asphere |
| 22 | 44.727 | 7.79 | 1.497 / 81.61 | element 13 |
| 23 | -24.863 | 2 | air |  |
| 24 | 71.748 | 1.87 | 1.497 / 81.61 | element 14 |
| 25 | 100 | 0.8 | 1.71736 / 29.52 | element 15 |
| 26 | 18.234 | 5.83 | air |  |
| 27 | 43.45 | 3.88 | 1.497 / 81.61 | element 16 |
| 28 | -49.551 | 9.4 | air |  |
| 29 | infinity | 4.11 | 1.51633 / 64.14 |  |
| 30 | infinity | 2.05 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -8.54431E-07 | 2.92406E-08 | 8.71166E-12 | 5.96446E-14 |
| 4 | -0.915 | 2.984E-05 | 5.87514E-08 | 5.70905E-10 | -3.59278E-13 |
| 15 | 0 | 1.16127E-06 | -3.18739E-09 | 2.26403E-12 | 0 |
| 16 | 0 | 6.73233E-06 | -3.06451E-08 | 5.06806E-11 | 0 |
| 20 | 0 | -8.16392E-06 | -5.09021E-08 | 1.56178E-10 | 0 |
| 21 | 0 | 1.79292E-05 | -1.71235E-08 | 1.86557E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.24 | mm | 0.049 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.45 deg | 10.14 | mm | 0.203 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `ih` (calculated 9.85957): table data and f agree; real chief ray at the
  printed half angle gives 9.86, about 3% under the printed IH in all four examples (probably the
  patent's sensor height or field angle convention, not a misread).
