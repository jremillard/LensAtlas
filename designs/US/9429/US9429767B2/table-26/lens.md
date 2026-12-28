# Zoom lens, 9 elements, 4.81 to 11.4 mm, f/2.44 to 3.93

- lens: US9429767B2/table-26
- source: US9429767B2
- example: Table 26, TABLE-US-00026 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.81 to 11.4
- f_number: 2.44 to 3.93
- half_field_deg: 38.32 to 18.28
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by HOYA CORPORATION from the patent "Imaging optical system". It has 9 elements and 6
aspheric surfaces. The focal length is 4.81 to 11.4 mm at f/2.44 to 3.93, with a half field of 38.32
to 18.28 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d16 | d18 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 4.81 | 2.44 | 38.32 | 9.184 | 1 | 2 | 0.374115 |
| 2 | 8.2 | 3.31 | 24.69 | 4.577 | 2.123 | 5.485 | 0.371015 |
| 3 | 11.4 | 3.93 | 18.28 | 1.965 | 4.295 | 5.924 | 0.369762 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.111 | 0.5 | 1.59201 / 67 | element 1, asphere |
| 2 | 5.388 | 1.887 | air | asphere |
| 3 | infinity | 6.591 | 1.83481 / 42.7 |  |
| 4 | infinity | 0.58 | air |  |
| 5 | -11.939 | 0.5 | 1.48749 / 70.4 | element 2 |
| 6 | 9.54 | 0.133 | air |  |
| 7 | 10.29 | 1.067 | 2.001 / 29.1 | element 3 |
| 8 | 28.484 | d8 | air |  |
| 9 | infinity | 0 | air | stop |
| 10 | 5.817 | 2.355 | 1.55332 / 71.7 | element 4, asphere |
| 11 | -10.787 | 0.1 | air | asphere |
| 12 | 9.336 | 1.763 | 1.59282 / 68.6 | element 5 |
| 13 | -8.353 | 0.8 | 1.83481 / 42.7 | element 6 |
| 14 | 4.298 | 0.385 | air |  |
| 15 | 5.089 | 2.527 | 1.437 / 95.1 | element 7 |
| 16 | -8.547 | d16 | air |  |
| 17 | -13.301 | 0.55 | 1.437 / 95.1 | element 8 |
| 18 | 8.595 | d18 | air |  |
| 19 | 15.689 | 1.703 | 1.54358 / 55.7 | element 9, asphere |
| 20 | -20.32 | 0.358 | air | asphere |
| 21 | infinity | 5.731 | 1.618 / 63.4 |  |
| 22 | infinity | 0.2 | air |  |
| 23 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -1.46163E-04 | 5.99875E-06 | -7.07285E-08 |
| 2 | 0 | -2.70938E-04 | -6.26339E-08 | 2.12433E-08 |
| 10 | 0 | -5.21061E-04 | -4.32213E-06 | -1.20903E-07 |
| 11 | 0 | 5.99071E-04 | -5.99544E-06 | 2.12931E-07 |
| 19 | 0 | 5.08712E-04 | -2.32495E-05 | 6.10136E-07 |
| 20 | 0 | 5.26876E-04 | -2.56073E-05 | 5.83607E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.81 | mm | 0.0192 | printed | TABLE-US-00026 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.377 | mm | 0.006 | printed | TABLE-US-00026 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.32 deg, position 1 | 3.14 | mm | 0.0628 | printed | TABLE-US-00026 or the text next to it |
| f_2 | focal length | position 2 | 8.2 | mm | 0.051 | printed | TABLE-US-00026 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.377 | mm | 0.006 | printed | TABLE-US-00026 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 24.69 deg, position 2 | 3.55 | mm | 0.071 | printed | TABLE-US-00026 or the text next to it |
| f_3 | focal length | position 3 | 11.4 | mm | 0.051 | printed | TABLE-US-00026 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.377 | mm | 0.006 | printed | TABLE-US-00026 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 18.28 deg, position 3 | 3.68 | mm | 0.0736 | printed | TABLE-US-00026 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `bf_3` (calculated 0.369762): fB is printed as a constant design value for all
  positions; paraxial focus from the rounded table differs by a few um to 0.02 mm.
