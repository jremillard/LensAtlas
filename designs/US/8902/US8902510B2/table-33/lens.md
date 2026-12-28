# Zoom lens, 10 elements, 5.14 to 14.81 mm, f/2.8 to 4.5

- lens: US8902510B2/table-33
- source: US8902510B2
- example: Table 33, TABLE-US-00033 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.14 to 14.81
- f_number: 2.8 to 4.5
- half_field_deg: 45.7 to 17.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Pentax Ricoh Imaging Company, Ltd. from the patent "Zoom lens system and optical
instrument using the same". It has 10 elements and 5 aspheric surfaces. The focal length is 5.14 to
14.81 mm at f/2.8 to 4.5, with a half field of 45.7 to 17.5 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d9 | d19 | d23 |
|---|---|---|---|---|---|---|
| 1 | 5.14 | 2.8 | 45.7 | 22.329 | 9.127 | 0.528796 |
| 2 | 10 | 3.6 | 25.3 | 7.129 | 14.721 | 0.528906 |
| 3 | 14.81 | 4.5 | 17.5 | 1.913 | 20.252 | 0.528518 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.013 | 1.637 | 1.7725 / 49.6 | element 1 |
| 2 | 14.571 | 0.2 | 1.52972 / 42.7 | element 2 |
| 3 | 11.842 | 1.683 | air | asphere |
| 4 | 19.641 | 1.2 | 1.8042 / 46.5 | element 3 |
| 5 | 9.766 | 2.985 | air |  |
| 6 | 118.199 | 1.2 | 1.7725 / 49.6 | element 4 |
| 7 | 11.391 | 3.494 | air |  |
| 8 | 17.332 | 2.489 | 1.84666 / 23.8 | element 5 |
| 9 | 62.012 | d9 | air |  |
| 10 | infinity | 1 | air | stop |
| 11 | 8.814 | 1.943 | 1.48749 / 70.4 | element 6 |
| 12 | 110.518 | 0.5 | air |  |
| 13 | 19.869 | 1.6 | 1.497 / 81.6 | element 7, asphere |
| 14 | -135.131 | 0.292 | air | asphere |
| 15 | 14.345 | 2.602 | 1.497 / 81.6 | element 8 |
| 16 | -11.35 | 3.048 | 1.8061 / 40.7 | element 9 |
| 17 | 7.191 | 0.312 | air |  |
| 18 | 8.878 | 2.224 | 1.55332 / 71.7 | element 10, asphere |
| 19 | -20.499 | d19 | air | asphere |
| 20 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 21 | infinity | 0.62 | air |  |
| 22 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -7.476E-05 | -1.42E-07 | -5.522E-09 |
| 13 | 0 | -2.224E-04 | -8.78E-06 | 0 |
| 14 | 0 | -1.259E-04 | -1.301E-05 | 1.531E-07 |
| 18 | 0 | 3.293E-04 | -1.557E-06 | 0 |
| 19 | 0 | 5.54E-04 | 1.037E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.14 | mm | 0.0206 | printed | TABLE-US-00033 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.53 | mm | 0.006 | printed | TABLE-US-00033 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 45.7 deg, position 1 | 4.65 | mm | 0.093 | printed | TABLE-US-00033 or the text next to it |
| f_2 | focal length | position 2 | 10 | mm | 0.051 | printed | TABLE-US-00033 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.53 | mm | 0.006 | printed | TABLE-US-00033 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 25.3 deg, position 2 | 4.65 | mm | 0.093 | printed | TABLE-US-00033 or the text next to it |
| f_3 | focal length | position 3 | 14.81 | mm | 0.0592 | printed | TABLE-US-00033 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.53 | mm | 0.00741 | printed | TABLE-US-00033 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 17.5 deg, position 3 | 4.65 | mm | 0.093 | printed | TABLE-US-00033 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
