# Zoom lens, 9 elements, 5.14 to 14.79 mm, f/2.8 to 4.6

- lens: US8824059B2/table-9
- source: US8824059B2
- example: Table 9, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.14 to 14.79
- f_number: 2.8 to 4.6
- half_field_deg: 46.1 to 17.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Pentax Ricoh Imaging Company, Ltd. from the patent "Zoom lens system and optical
instrument using the same". It has 9 elements and 5 aspheric surfaces. The focal length is 5.14 to
14.79 mm at f/2.8 to 4.6, with a half field of 46.1 to 17.6 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d9 | d17 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 5.14 | 2.8 | 46.1 | 4.828 | 20.076 | 9.198 | 0.528068 |
| 2 | 10.01 | 3.7 | 25.5 | 3.577 | 6.12 | 15.067 | 0.527196 |
| 3 | 14.79 | 4.6 | 17.6 | 3.373 | 1.343 | 20.615 | 0.527147 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.132 | 1.637 | 1.804 / 41.3 | element 1 |
| 2 | 21.174 | 0.2 | 1.52972 / 42.7 | element 2 |
| 3 | 15.721 | 1.2 | air | asphere |
| 4 | 27.38 | 1.349 | 1.804 / 44.2 | element 3 |
| 5 | 9.537 | 3.051 | air |  |
| 6 | 120.978 | 1.1 | 1.6968 / 55.5 | element 4 |
| 7 | 10.544 | d7 | air |  |
| 8 | 16.317 | 2.51 | 1.84666 / 23.8 | element 5 |
| 9 | 49.115 | d9 | air |  |
| 10 | infinity | 1 | air | stop |
| 11 | 7.355 | 4.857 | 1.49839 / 81.4 | element 6, asphere |
| 12 | -36.948 | 0.177 | air | asphere |
| 13 | 16.632 | 2.019 | 1.497 / 81.6 | element 7 |
| 14 | -17.275 | 2.02 | 1.834 / 37.3 | element 8 |
| 15 | 9.369 | 0.64 | air |  |
| 16 | 13.748 | 2.019 | 1.552 / 68.6 | element 9, asphere |
| 17 | -18.593 | d17 | air | asphere |
| 18 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 19 | infinity | 0.62 | air |  |
| 20 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -7.135E-05 | -2.976E-07 | 4.932E-10 |
| 11 | 0 | -7.119E-05 | -2.973E-06 | 0 |
| 12 | 0 | 4.369E-04 | -1.219E-05 | 2.646E-07 |
| 16 | 0 | 6.438E-04 | -1.986E-05 | 0 |
| 17 | 0 | 7.189E-04 | 3.582E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.14 | mm | 0.0206 | printed | TABLE-US-00009 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.53 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 46.1 deg, position 1 | 4.65 | mm | 0.093 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 10.01 | mm | 0.04 | printed | TABLE-US-00009 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.53 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 25.5 deg, position 2 | 4.65 | mm | 0.093 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 14.79 | mm | 0.0592 | printed | TABLE-US-00009 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.53 | mm | 0.00739 | printed | TABLE-US-00009 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 17.6 deg, position 3 | 4.65 | mm | 0.093 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
