# Zoom lens, 7 elements, 6.72 mm, f/2.8

- lens: US7764439B2/lens-table-2
- source: US7764439B2
- example: Lens table 2, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.72
- f_number: 2.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and image pickup apparatus
using the same". It has 7 elements and 6 aspheric surfaces. The focal length is 6.72 mm at f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 7 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.417 | 3 | 1.497 / 81.54 | element 1, asphere |
| 2 | -22.1 | 1.01 | air | asphere |
| 3 | -9.247 | 0.9 | 1.8061 / 40.92 | element 2, asphere |
| 4 | 6.052 | 0.94 | air | asphere |
| 5 | 7.836 | 1.8 | 1.92286 / 18.9 | element 3 |
| 6 | 16.764 | 10.05 | air |  |
| 7 | infinity | 0.1 | air | stop |
| 8 | 4.572 | 3.9 | 1.72916 / 54.68 | element 4 |
| 9 | -14.332 | 0.9 | 1.84666 / 23.78 | element 5 |
| 10 | 12.814 | 0.7 | air | asphere |
| 11 | 26.959 | 1.02 | 1.84666 / 23.78 | element 6 |
| 12 | 14.999 | 2.3 | air |  |
| 13 | 11.941 | 1.9 | 1.84666 / 23.78 | element 7, asphere |
| 14 | 28.471 | 3.98 | air |  |
| 15 | infinity | 0.5 | 1.54771 / 62.84 |  |
| 16 | infinity | 0.5 | air |  |
| 17 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 4.1 | 3.82385E-05 | -1.7791E-06 | 5.04624E-08 | 0 |
| 2 | -11.082 | 1.87893E-05 | -6.86108E-07 | 2.91543E-08 | 0 |
| 3 | -16.614 | -4.34117E-04 | -9.15619E-06 | 1.71947E-06 | 0 |
| 4 | -0.771 | 2.02655E-03 | -1.76117E-04 | 1.00471E-05 | 0 |
| 10 | 0.453 | 3.65177E-03 | 1.05456E-04 | 2.85132E-05 | 3.05422E-06 |
| 13 | 0.146 | -5.24908E-05 | 2.38424E-06 | -9.36868E-08 | 1.71014E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.72 | mm | 0.0269 | printed | lens table of Lens table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 2, 6, 12, 14 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
