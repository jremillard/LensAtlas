# Zoom lens, 10 elements, 3.11 to 29.81 mm, f/1.65 to 4.5

- lens: US9784955B2/table-4
- source: US9784955B2
- example: TABLE-US-00004 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.11 to 29.81
- f_number: 1.65 to 4.5
- half_field_deg: 58.5 to 6.51
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 10 elements and 4 aspheric surfaces. The focal length is 3.11 to 29.81
mm at f/1.65 to 4.5, with a half field of 58.5 to 6.51 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d9 | d17 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.11 | 1.65 | 58.5 | 0.5 | 52.05 | 1.66 | 1.46 | 3.78414 |
| 2 | 13.6 | 2.68 | 14.3 | 28.31 | 11.39 | 2.44 | 13.52 | 3.78879 |
| 3 | 29.81 | 4.5 | 6.51 | 17.24 | 1.5 | 6.2 | 30.73 | 3.72949 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.555 | 4.37 | 1.69680 / 55.5 | element 1 |
| 2 | 78.726 | d2 | air |  |
| 3 | 39.833 | 1.3 | 1.91082 / 35.3 | element 2 |
| 4 | 14.149 | 4.33 | air |  |
| 5 | 20.407 | 0.9 | 1.77250 / 49.6 | element 3 |
| 6 | 11.996 | 7.06 | air |  |
| 7 | -55.904 | 0.7 | 1.83481 / 42.7 | element 4 |
| 8 | 16.432 | 3.22 | 1.95906 / 17.5 | element 5 |
| 9 | 64.489 | d9 | air |  |
| 10 | infinity | 1.03 | air | stop |
| 11 | 11.954 | 3.67 | 1.49710 / 81.6 | element 6, asphere |
| 12 | -38.954 | 2.86 | air | asphere |
| 13 | 9.341 | 2.43 | 1.49700 / 81.5 | element 7 |
| 14 | 19.834 | 0.45 | 2.00100 / 29.1 | element 8 |
| 15 | 8.332 | 4.05 | air |  |
| 16 | 13.395 | 6.02 | 1.59522 / 67.7 | element 9 |
| 17 | -27.183 | d17 | air |  |
| 18 | -36.005 | 0.67 | 1.55332 / 71.7 | element 10, asphere |
| 19 | 47.326 | d19 | air | asphere |
| 20 | infinity | 1.44 | 1.51633 / 64.1 | prism, filter or cover glass |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | -0.642118 | -1.70544E-05 | 2.6457E-08 | -2.14831E-10 |
| 12 | 1.53747 | 3.78429E-05 | -1.04281E-08 | -5.92943E-10 |
| 18 | 5.52229 | -3.34129E-04 | -1.84867E-10 | 1.71488E-07 |
| 19 | -17.0338 | -2.06412E-04 | 1.9352E-07 | 1.9892E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.11 | mm | 0.0124 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 13.6 | mm | 0.0544 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 14.3 deg, position 2 | 3.4 | mm | 0.068 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 29.81 | mm | 0.119 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 6.51 deg, position 3 | 3.4 | mm | 0.068 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- The table ends with a glass. A plane surface behind it is added.
