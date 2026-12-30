# Camera lens, 9 elements, 5.07 mm, f/3.3

- lens: US7791817B2/example-3
- source: US7791817B2
- example: Example 3, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.07
- f_number: 3.3
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Imaging Corp. from the patent "Electronic image pickup apparatus". It has 9
elements and 5 aspheric surfaces. The focal length is 5.07 mm at f/3.3.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.875 | 1 | 1.85135 / 40.1 | element 1 |
| 2 | 6.325 | 3.1 | air | asphere |
| 3 | infinity | 7.8 | 1.83481 / 42.71 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 1354.124 | 0.66 | 1.497 / 81.54 | element 2 |
| 6 | 10.228 | 1.72 | 1.90366 / 31.31 | element 3 |
| 7 | 29.207 | 16.63 | air |  |
| 8 | infinity | 0.75 | air | stop |
| 9 | 11.431 | 3.25 | 1.59201 / 67.02 | element 4, asphere |
| 10 | -14.592 | 0.1 | air | asphere |
| 11 | 7.477 | 2 | 1.741 / 52.64 | element 5 |
| 12 | -49.707 | 0.1 | air |  |
| 13 | -173.749 | 1.51 | 1.883 / 40.76 | element 6 |
| 14 | -9.286 | 0.66 | 1.90366 / 31.31 | element 7 |
| 15 | 4.418 | 3.24 | air |  |
| 16 | 49.887 | 0.7 | 1.804 / 46.57 | element 8 |
| 17 | 16.178 | 3.92 | air |  |
| 18 | 10.157 | 3.57 | 1.58913 / 61.25 | element 9, asphere |
| 19 | -12.911 | 0.5 | air | asphere |
| 20 | infinity | 0.5 | 1.54771 / 62.84 |  |
| 21 | infinity | 0.5 | air |  |
| 22 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 23 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | -1.80433E-04 | -6.62233E-07 | -4.72215E-07 | 1.8681E-08 | -3.99354E-10 |
| 9 | 0 | -2.48988E-04 | -9.02312E-06 | 4.37993E-07 | -2.13163E-08 | 0 |
| 10 | 0 | 5.94815E-05 | -5.56616E-06 | 2.19551E-07 | -1.34713E-08 | 0 |
| 18 | 0 | -1.11958E-03 | 8.51909E-05 | -2.98901E-06 | 2.01912E-08 | 0 |
| 19 | 0 | -2.72379E-03 | 3.73308E-04 | -2.00079E-05 | 4.70692E-07 | -4.35154E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.07 | mm | 0.0203 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 7, 15, 17 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
