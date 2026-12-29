# Zoom lens, 6 elements, 6.3 to 18.89 mm, f/3 to 5.6

- lens: US7952813B2/table-7
- source: US7952813B2
- example: Table 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.3 to 18.89
- f_number: 3 to 5.6
- half_field_deg: 33 to 11.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "Zoom lens system and electronic imaging apparatus
that uses the same". It has 6 elements and 6 aspheric surfaces. The focal length is 6.3 to 18.89 mm
at f/3 to 5.6, with a half field of 33 to 11.6 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 |
|---|---|---|---|---|---|---|
| 1 | 6.3 | 3 | 33 | 12.24 | 4.23 | 2.62 |
| 2 | 10.85 | 4 | 19.8 | 5.09 | 8.88 | 1.9 |
| 3 | 18.89 | 5.6 | 11.6 | 0.36 | 15.4 | 1.7 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.882 | 0.7 | 1.7725 / 49.6 | element 1 |
| 2 | 5.84 | 1.62 | air |  |
| 3 | 8.361 | 1.49 | 1.632 / 23 | element 2, asphere |
| 4 | 14.614 | d4 | air | asphere |
| 5 | 4.697 | 1.77 | 1.883 / 40.8 | element 3 |
| 6 | -9.069 | 0.5 | 1.76182 / 26.5 | element 4 |
| 7 | 15.47 | 0.38 | air |  |
| 8 | 10.876 | 0.59 | 1.632 / 23 | element 5, asphere |
| 9 | 3.955 | d9 | air | asphere |
| 10 | 21.862 | 1.69 | 1.54358 / 55.7 | element 6, asphere |
| 11 | -16.673 | d11 | air | asphere |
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
| f_1 | focal length | position 1 | 6.3 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.59 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 10.85 | mm | 0.0434 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.59 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 18.89 | mm | 0.0756 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.59 | mm | 0.00945 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: positions,
  thicknesses.
- **Doubtful value** `bf_1` (calculated 0.574334): the patent means something else, or the number is
  misprinted.
- **Doubtful values** `bf_2` (calculated 0.56003), `bf_3` (calculated 0.548084): printed fB 0.59
  against the paraxial focus of the two-decimal table.
