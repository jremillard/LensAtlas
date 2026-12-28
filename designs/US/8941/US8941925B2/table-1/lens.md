# Zoom lens, 13 elements, 4.55 to 134.21 mm, f/3.5 to 6.3

- lens: US8941925B2/table-1
- source: US8941925B2
- example: Table 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.55 to 134.21
- f_number: 3.5 to 6.3
- half_field_deg: 40.5 to 1.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "Zoom lens system". It has 13 elements and 8
aspheric surfaces. The focal length is 4.55 to 134.21 mm at f/3.5 to 6.3, with a half field of 40.5
to 1.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d21 | d23 | d25 | d27 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.55 | 3.5 | 40.5 | 0.5 | 20.406 | 3.42 | 2.632 | 3 | 1.129086 |
| 2 | 24.71 | 5.4 | 9 | 18.747 | 7.298 | 4.868 | 4.525 | 10.294 | 1.127736 |
| 3 | 134.21 | 6.3 | 1.7 | 31.17 | 0.6 | 2.22 | 17.349 | 5.951 | 1.13047 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.191 | 1.1 | 1.834 / 37.3 | element 1 |
| 2 | 25.314 | 4.36 | 1.437 / 95.1 | element 2 |
| 3 | -201.636 | 0.1 | air |  |
| 4 | 24.998 | 3.15 | 1.59282 / 68.6 | element 3 |
| 5 | 221.867 | d5 | air |  |
| 6 | -97.487 | 0.7 | 1.76802 / 49.2 | element 4, asphere |
| 7 | 6.175 | 2.52 | air | asphere |
| 8 | 120 | 1.11 | 1.80518 / 25.5 | element 5 |
| 9 | -37.78 | 0.89 | air |  |
| 10 | -10.701 | 0.6 | 1.7725 / 49.6 | element 6 |
| 11 | 16.905 | 0.05 | air |  |
| 12 | 12.601 | 1.66 | 1.92286 / 20.9 | element 7 |
| 13 | 106.459 | d13 | air |  |
| 14 | infinity | 0 | air | stop |
| 15 | 6.97 | 3.1 | 1.62041 / 60.3 | element 8, asphere |
| 16 | -15.974 | 0.1 | air | asphere |
| 17 | 23.731 | 2 | 1.59349 / 67 | element 9 |
| 18 | -7.48 | 0.5 | 1.883 / 40.8 | element 10 |
| 19 | 5.742 | 0.48 | air |  |
| 20 | 7.585 | 2.11 | 1.48749 / 70.4 | element 11 |
| 21 | -7.585 | d21 | air |  |
| 22 | -14.589 | 1.35 | 1.4971 / 81.6 | element 12, asphere |
| 23 | 24.41 | d23 | air | asphere |
| 24 | 13.5 | 1.9 | 1.54358 / 55.7 | element 13, asphere |
| 25 | 71.516 | d25 | air | asphere |
| 26 | infinity | 0.8 | 1.5168 / 64.2 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 3.392E-04 | -3.614E-06 | 7.695E-09 | 0 |
| 7 | 0 | 2.671E-04 | 6.951E-06 | 4.191E-07 | 0 |
| 15 | -1 | -1.01E-04 | -7.181E-06 | -7.905E-08 | -9.87E-08 |
| 16 | 0 | -7.388E-05 | -2.511E-06 | -2.285E-06 | 0 |
| 22 | 0 | 3.893E-04 | 1.268E-04 | -1.232E-05 | 4.136E-07 |
| 23 | 0 | 4.992E-04 | 7.303E-05 | -4.028E-06 | 0 |
| 24 | 0 | -3.981E-04 | -9.094E-06 | -2.257E-07 | -1.793E-08 |
| 25 | 0 | -5.597E-04 | -8.508E-06 | -5.52E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.55 | mm | 0.0182 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.13 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.5 deg, position 1 | 3.66 | mm | 0.0732 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 24.71 | mm | 0.0988 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.13 | mm | 0.0124 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 9.0 deg, position 2 | 3.85 | mm | 0.077 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 134.21 | mm | 0.537 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.13 | mm | 0.0671 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.7 deg, position 3 | 3.85 | mm | 0.077 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih_1` (calculated 3.36792): the printed height may be that of the image
  sensor, or a rounded field angle.
