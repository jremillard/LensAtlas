# Zoom lens, 6 elements, 6.45 to 19.35 mm, f/3.1 to 5.8

- lens: US7952813B2/table-9
- source: US7952813B2
- example: Table 9, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.45 to 19.35
- f_number: 3.1 to 5.8
- half_field_deg: 32.1 to 11.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "Zoom lens system and electronic imaging apparatus
that uses the same". It has 6 elements and 6 aspheric surfaces. The focal length is 6.45 to 19.35 mm
at f/3.1 to 5.8, with a half field of 32.1 to 11.3 degrees. The table gives 3 positions.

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
| 1 | 6.45 | 3.1 | 32.1 | 12.77 | 4.51 | 2.78 |
| 2 | 10.85 | 4.1 | 19.8 | 5.53 | 9.32 | 1.9 |
| 3 | 19.35 | 5.8 | 11.3 | 0.3 | 16.47 | 1.7 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.708 | 0.86 | 1.883 / 40.8 | element 1 |
| 2 | 5.594 | 1.26 | air |  |
| 3 | 9.805 | 1.79 | 1.60641 / 27.2 | element 2, asphere |
| 4 | -431.893 | d4 | air | asphere |
| 5 | 4.959 | 1.67 | 1.883 / 40.8 | element 3 |
| 6 | -9.114 | 0.65 | 1.80518 / 25.4 | element 4 |
| 7 | 14.146 | 0.7 | air |  |
| 8 | 11.369 | 0.5 | 1.60641 / 27.2 | element 5, asphere |
| 9 | 4.649 | d9 | air | asphere |
| 10 | 16.718 | 1.93 | 1.54358 / 55.7 | element 6, asphere |
| 11 | -41.284 | d11 | air | asphere |
| 12 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 13 | infinity | 0.51 | air |  |
| 14 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 15 | infinity | 0.576908 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 2.4409E-04 | -1.8974E-06 | -2.5861E-07 | 2.2287E-08 |
| 4 | 0 | -2.6934E-04 | -1.1659E-05 | -6.7269E-08 | 1.7042E-09 |
| 8 | 0 | 6.0799E-05 | -1.8751E-04 | -4.1067E-05 | 4.8219E-06 |
| 9 | 0 | 4.201E-03 | -1.0048E-04 | 2.1174E-05 | 2.5633E-07 |
| 10 | 0 | 4.5177E-04 | -5.3144E-05 | 4.9966E-06 | -1.0826E-07 |
| 11 | 0 | 9.7248E-04 | -1.4316E-04 | 1.0781E-05 | -2.294E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.45 | mm | 0.0258 | printed | TABLE-US-00009 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.59 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 10.85 | mm | 0.0434 | printed | TABLE-US-00009 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.59 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 19.35 | mm | 0.0774 | printed | TABLE-US-00009 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.59 | mm | 0.00968 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: positions,
  thicknesses.
- **Doubtful value** `bf_1` (calculated 0.576908): the patent means something else, or the number is
  misprinted.
