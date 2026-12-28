# Zoom lens, 9 elements, 5.14 to 14.86 mm, f/2.8 to 4.6

- lens: US8902510B2/table-17
- source: US8902510B2
- example: Table 17, TABLE-US-00017 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.14 to 14.86
- f_number: 2.8 to 4.6
- half_field_deg: 46.2 to 17.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Pentax Ricoh Imaging Company, Ltd. from the patent "Zoom lens system and optical
instrument using the same". It has 9 elements and 5 aspheric surfaces. The focal length is 5.14 to
14.86 mm at f/2.8 to 4.6, with a half field of 46.2 to 17.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d17 | d21 |
|---|---|---|---|---|---|---|
| 1 | 5.14 | 2.8 | 46.2 | 21.728 | 9.687 | 0.528362 |
| 2 | 10 | 3.7 | 25.5 | 7.057 | 15.505 | 0.528259 |
| 3 | 14.86 | 4.6 | 17.5 | 1.988 | 21.317 | 0.529165 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.339 | 1.64 | 1.7725 / 49.6 | element 1 |
| 2 | 14.42 | 0.2 | 1.52972 / 42.7 | element 2 |
| 3 | 11.978 | 1.44 | air | asphere |
| 4 | 17.55 | 1.2 | 1.8042 / 46.5 | element 3 |
| 5 | 8.6 | 3.86 | air |  |
| 6 | -447.347 | 1.2 | 1.7725 / 49.6 | element 4 |
| 7 | 12.8 | 2.763 | air |  |
| 8 | 16.9 | 2.529 | 1.84666 / 23.8 | element 5 |
| 9 | 68.597 | d9 | air |  |
| 10 | infinity | 1 | air | stop |
| 11 | 7.991 | 5.22 | 1.497 / 81.6 | element 6, asphere |
| 12 | -33.33 | 0.28 | air | asphere |
| 13 | 14.372 | 2.42 | 1.497 / 81.6 | element 7 |
| 14 | -16.821 | 2.02 | 1.834 / 37.3 | element 8 |
| 15 | 9.93 | 0.39 | air |  |
| 16 | 15.811 | 2.29 | 1.55332 / 71.7 | element 9, asphere |
| 17 | -20.704 | d17 | air | asphere |
| 18 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 19 | infinity | 0.62 | air |  |
| 20 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -6.621E-05 | -1.494E-07 | -4.856E-09 |
| 11 | 0 | -6.786E-05 | -9.051E-07 | 0 |
| 12 | 0 | 3.234E-04 | -5.863E-06 | 1.604E-07 |
| 16 | 0 | 4.793E-04 | -1.44E-05 | 0 |
| 17 | 0 | 5.626E-04 | 2.871E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.14 | mm | 0.0206 | printed | TABLE-US-00017 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.53 | mm | 0.006 | printed | TABLE-US-00017 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 46.2 deg, position 1 | 4.65 | mm | 0.093 | printed | TABLE-US-00017 or the text next to it |
| f_2 | focal length | position 2 | 10 | mm | 0.051 | printed | TABLE-US-00017 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.53 | mm | 0.006 | printed | TABLE-US-00017 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 25.5 deg, position 2 | 4.65 | mm | 0.093 | printed | TABLE-US-00017 or the text next to it |
| f_3 | focal length | position 3 | 14.86 | mm | 0.0594 | printed | TABLE-US-00017 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.53 | mm | 0.00743 | printed | TABLE-US-00017 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 17.5 deg, position 3 | 4.65 | mm | 0.093 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
