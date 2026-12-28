# Zoom lens, 10 elements, 4.15 to 19.5 mm, f/2.48 to 5.85

- lens: US9429767B2/table-1
- source: US9429767B2
- example: Table 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.15 to 19.5
- f_number: 2.48 to 5.85
- half_field_deg: 36.95 to 8.91
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by HOYA CORPORATION from the patent "Imaging optical system". It has 10 elements and 10
aspheric surfaces. The focal length is 4.15 to 19.5 mm at f/2.48 to 5.85, with a half field of 36.95
to 8.91 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d16 | d20 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 4.15 | 2.48 | 36.95 | 13.682 | 1.598 | 1.5 | 0.373121 |
| 2 | 8.96 | 3.96 | 19.03 | 6.762 | 1.989 | 8.03 | 0.376392 |
| 3 | 19.5 | 5.85 | 8.91 | 0.4 | 10.259 | 6.122 | 0.392669 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -187.912 | 0.4 | 1.4971 / 81.6 | element 1, asphere |
| 2 | 4.834 | 1.676 | air | asphere |
| 3 | infinity | 4 | 1.91082 / 35.3 |  |
| 4 | infinity | 0.093 | air |  |
| 5 | -100 | 0.967 | 1.94594 / 18 | element 2 |
| 6 | -19.84 | 0.347 | air |  |
| 7 | -7.535 | 0.6 | 1.72903 / 54 | element 3, asphere |
| 8 | -18.248 | d8 | air | asphere |
| 9 | infinity | 0 | air | stop |
| 10 | 5.626 | 1.67 | 1.59201 / 67 | element 4, asphere |
| 11 | -16.413 | 0.1 | air | asphere |
| 12 | 9.186 | 1.349 | 1.497 / 81.6 | element 5 |
| 13 | -22.807 | 0.904 | 1.91082 / 35.3 | element 6 |
| 14 | 5.366 | 0.574 | air |  |
| 15 | 12.436 | 1.307 | 1.59349 / 67 | element 7 |
| 16 | -9.816 | d16 | air |  |
| 17 | -10.999 | 0.649 | 1.92286 / 20.9 | element 8 |
| 18 | -7.194 | 0.83 | air |  |
| 19 | -8.649 | 0.5 | 1.8208 / 42.7 | element 9, asphere |
| 20 | 22.527 | d20 | air | asphere |
| 21 | 44.965 | 1.462 | 1.54358 / 55.7 | element 10, asphere |
| 22 | -10.407 | 0.41 | air | asphere |
| 23 | infinity | 4.6 | 1.6968 / 55.5 |  |
| 24 | infinity | 0.2 | air |  |
| 25 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -5.91655E-04 | 4.19242E-05 | -9.44752E-07 |
| 2 | -0.7783 | 1.59951E-04 | 3.21429E-05 | 4.33866E-06 |
| 7 | 0 | 1.49614E-03 | -6.16539E-06 | 1.72731E-06 |
| 8 | 0 | 9.64306E-04 | -2.03742E-05 | 1.21174E-06 |
| 10 | -1.6707 | 6.76523E-04 | -1.18495E-07 | 0 |
| 11 | 0 | 6.45073E-04 | -8.98571E-06 | 0 |
| 19 | 0 | -1.68757E-04 | -1.5403E-04 | -2.92815E-06 |
| 20 | 0 | 2.10232E-04 | -1.12353E-04 | -4.61782E-06 |
| 21 | 0 | -2.13837E-04 | 0 | 0 |
| 22 | 0 | -7.27547E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.15 | mm | 0.0166 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.37 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.95 deg, position 1 | 2.54 | mm | 0.0508 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 8.96 | mm | 0.0358 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.37 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 19.03 deg, position 2 | 2.98 | mm | 0.0596 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 19.5 | mm | 0.078 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.37 | mm | 0.00975 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 8.91 deg, position 3 | 3.08 | mm | 0.0616 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `bf_2` (calculated 0.376392), `bf_3` (calculated 0.392669): fB is printed as a
  constant design value for all positions; paraxial focus from the rounded table differs by a few um
  to 0.02 mm.
