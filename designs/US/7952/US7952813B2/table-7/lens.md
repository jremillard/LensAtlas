# Camera lens, 6 elements, 6.3 mm, f/3

- lens: US7952813B2/table-7
- source: US7952813B2
- example: Table 7, TABLE-US-00007 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.3
- f_number: 3
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Hoya Corporation from the patent "Zoom lens system and electronic imaging apparatus
that uses the same". It has 6 elements and 6 aspheric surfaces. The focal length is 6.3 mm at f/3.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.882 | 0.7 | 1.7725 / 49.6 | element 1 |
| 2 | 5.84 | 1.62 | air |  |
| 3 | 8.361 | 1.49 | 1.632 / 23 | element 2, asphere |
| 4 | 14.614 | 12.24 | air | asphere |
| 5 | 4.697 | 1.77 | 1.883 / 40.8 | element 3 |
| 6 | -9.069 | 0.5 | 1.76182 / 26.5 | element 4 |
| 7 | 15.47 | 0.38 | air |  |
| 8 | 10.876 | 0.59 | 1.632 / 23 | element 5, asphere |
| 9 | 3.955 | 4.23 | air | asphere |
| 10 | 21.862 | 1.69 | 1.54358 / 55.7 | element 6, asphere |
| 11 | -16.673 | 2.62 | air | asphere |
| 12 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 13 | infinity | 0.51 | air |  |
| 14 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 15 | infinity | 0.574334 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -9.758E-05 | -8.4596E-06 | -2.6292E-07 | 5.3175E-08 |
| 4 | 0 | -3.6397E-04 | -2.0857E-06 | 7.7876E-07 | 2.784E-08 |
| 8 | 0 | -2.353E-03 | 1.1651E-03 | -6.3739E-04 | 9.9856E-05 |
| 9 | 0 | 1.7509E-03 | 1.4398E-03 | -6.8857E-04 | 1.301E-04 |
| 10 | 0 | 4.5973E-04 | -4.2921E-05 | 6.4782E-06 | -2.0012E-07 |
| 11 | 0 | -4.7593E-05 | -1.3251E-04 | 1.2461E-05 | -3.2817E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.3 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.59 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf`
  (calculated 0.574334). The patent means something else, or the number was misread.
