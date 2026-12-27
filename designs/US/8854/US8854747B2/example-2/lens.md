# Camera lens, 7 elements, 22.5 mm, f/2.05

- lens: US8854747B2/example-2
- source: US8854747B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 22.5
- f_number: 2.05
- half_field_deg: 31.26
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Optical system and image pickup apparatus
including the same". It has 7 elements and 2 aspheric surfaces. The focal length is 22.5 mm at
f/2.05, with a half field of 31.26 degrees.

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
- Half field: 31.26 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -28.881 | 0.7 | 1.51823 / 58.9 | element 1 |
| 2 | 12.313 | 0.78 | air |  |
| 3 | 13.825 | 3.25 | 1.83481 / 42.7 | element 2 |
| 4 | -58.088 | 1.65 | air |  |
| 5 | infinity | 1.6 | air | stop |
| 6 | 20.594 | 4.41 | 1.883 / 40.8 | element 3 |
| 7 | -9.942 | 0.8 | 1.80518 / 25.4 | element 4 |
| 8 | 20.069 | 2.96 | air |  |
| 9 | -8.784 | 0.8 | 1.66998 / 39.3 | element 5 |
| 10 | 701.578 | 0.15 | air |  |
| 11 | 61.475 | 4.24 | 1.854 / 40.4 | element 6, asphere |
| 12 | -15.596 | 0.67 | air | asphere |
| 13 | -35.845 | 3.22 | 1.6968 / 55.5 | element 7 |
| 14 | -17.448 | 15.72 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 0 | 3.61389E-06 | 4.95728E-07 | 1.60799E-09 |
| 12 | 0 | 8.80314E-05 | 5.29549E-07 | 8.10108E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 22.5 | mm | 0.09 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
