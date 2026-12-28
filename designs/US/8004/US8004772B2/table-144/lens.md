# Zoom lens, 7 elements, 4.839 to 24.708 mm, f/2.88 to 6.65

- lens: US8004772B2/table-144
- source: US8004772B2
- example: Table 144, TABLE-US-00144 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.839 to 24.708
- f_number: 2.88 to 6.65
- half_field_deg: 38.82 to 8.34
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 7 elements and 3 aspheric surfaces. The focal length is 4.839 to 24.708 mm at f/2.88 to 6.65,
with a half field of 38.82 to 8.34 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d11 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 4.8387 | 2.88073 | 38.8209 | 11.44 | 0.9838 | 4.6478 | 1.063253 |
| 2 | 10.409 | 4.54052 | 19.4873 | 3.4674 | 6.4142 | 5.4791 | 1.069531 |
| 3 | 24.7076 | 6.64735 | 8.3429 | 0.15 | 25.129 | 1.7725 | 0.974792 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.988 | 1.35 | 1.883 / 40.8 | element 1, asphere |
| 2 | 4.844 | 1.425 | air | asphere |
| 3 | 6.476 | 1.6 | 1.92287 / 18.9 | element 2 |
| 4 | 9.526 | d4 | air |  |
| 5 | 4.208 | 2 | 1.78129 / 58 | element 3, asphere |
| 6 | 9.08 | 0.5 | 1.64147 / 23.9 | element 4 |
| 7 | 3.673 | 0.48 | air |  |
| 8 | 8.429 | 0.5 | 1.75881 / 27.4 | element 5 |
| 9 | 4.046 | 2 | 1.60469 / 40.7 | element 6 |
| 10 | -12.41 | 0.3 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 110.981 | 1.6 | 1.60311 / 60.6 | element 7 |
| 13 | -22.556 | d13 | air |  |
| 14 | infinity | 1.4 | 1.51633 / 64.1 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 3.22213E-04 | -5.8078E-06 | 5.15896E-08 | 0 |
| 2 | -1.5152 | 1.64681E-03 | 1.57014E-05 | -4.00394E-07 | 1.75249E-08 |
| 5 | -0.440198 | 1.03406E-06 | 1.84751E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.8387 | mm | 0.0194 | printed | TABLE-US-00144 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.06325 | mm | 0.006 | printed | TABLE-US-00144 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.8209 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00144 or the text next to it |
| f_2 | focal length | position 2 | 10.409 | mm | 0.0416 | printed | TABLE-US-00144 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.06953 | mm | 0.006 | printed | TABLE-US-00144 or the text next to it |
| f_3 | focal length | position 3 | 24.7076 | mm | 0.0988 | printed | TABLE-US-00144 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.97479 | mm | 0.0124 | printed | TABLE-US-00144 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
