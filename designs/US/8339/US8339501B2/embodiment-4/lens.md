# Zoom lens, 18 elements, 4.6 to 169.998 mm, f/2.94 to 6.3

- lens: US8339501B2/embodiment-4
- source: US8339501B2
- example: Embodiment 4, TABLE-US-00011 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.6 to 169.998
- f_number: 2.94 to 6.3
- half_field_deg: 43.54 to 1.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 18 elements and 4 aspheric surfaces. The focal length is 4.6 to 169.998 mm at f/2.94 to 6.3,
with a half field of 43.54 to 1.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d16 | d17 | d26 | d30 | d32 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.6001 | 2.9366 | 43.5354 | 0.4162 | 33.5559 | 3 | 8.8581 | 8.8718 | 0.881574 |
| 2 | 24.7213 | 3.72365 | 8.9679 | 27.0211 | 7.5227 | 2 | 13.0528 | 19.3824 | 0.878483 |
| 3 | 169.9977 | 6.30451 | 1.302 | 45.361 | 2.0021 | 0 | 41.1415 | 1.0499 | 0.940738 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 109.533 | 1.25 | 1.85026 / 32.3 | element 1 |
| 2 | 47.161 | 0.01 | 1.56732 / 42.8 | element 2 |
| 3 | 47.161 | 3.539 | 1.497 / 81.6 | element 3 |
| 4 | 256.15 | 0.15 | air |  |
| 5 | 56.405 | 3.451 | 1.497 / 81.6 | element 4 |
| 6 | -1968.13 | 0.15 | air |  |
| 7 | 40.443 | 2.472 | 1.618 / 63.3 | element 5 |
| 8 | 91.896 | d8 | air |  |
| 9 | 982.478 | 1.2 | 1.8047 / 41 | element 6, asphere |
| 10 | 7.773 | 4.636 | air | asphere |
| 11 | -19.808 | 0.7 | 1.8042 / 46.5 | element 7 |
| 12 | 19.265 | 0.01 | 1.56732 / 42.8 | element 8 |
| 13 | 19.265 | 1.366 | 1.92286 / 20.9 | element 9 |
| 14 | 71.216 | 0.15 | air |  |
| 15 | 21.259 | 1.409 | 1.92286 / 20.9 | element 10 |
| 16 | 93.16 | d16 | air |  |
| 17 | infinity | d17 | air | stop |
| 18 | infinity | 1.2 | air |  |
| 19 | 14.063 | 1.779 | 1.58332 / 59.1 | element 11, asphere |
| 20 | -62.979 | 3.974 | air |  |
| 21 | 22.99 | 1.385 | 1.60311 / 60.7 | element 12 |
| 22 | -32.572 | 0.01 | 1.56732 / 42.8 | element 13 |
| 23 | -32.572 | 0.7 | 1.8061 / 33.3 | element 14 |
| 24 | 14.2 | 0.648 | air |  |
| 25 | 291.329 | 1.348 | 1.497 / 81.6 | element 15 |
| 26 | -16.757 | d26 | air |  |
| 27 | 23.035 | 2.044 | 1.60602 / 57.4 | element 16, asphere |
| 28 | -29.52 | 0.01 | 1.56732 / 42.8 | element 17 |
| 29 | -29.52 | 0.6 | 1.71736 / 29.5 | element 18 |
| 30 | -144.352 | d30 | air |  |
| 31 | infinity | 0.9 | 1.5168 / 64.2 |  |
| 32 | infinity | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 9 | 0 | 1.86712E-04 | -4.24505E-06 | 7.40316E-08 | -7.95536E-10 | 3.30152E-12 |
| 10 | 0 | 1.81554E-04 | -7.75409E-07 | -1.18559E-07 | 9.97285E-09 | -1.88872E-10 |
| 19 | 0 | -7.74497E-05 | 8.1324E-08 | 1.67999E-09 | 0 | 0 |
| 27 | 0 | 1.88527E-06 | 4.48423E-08 | -7.98155E-10 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.6001 | mm | 0.0184 | printed | TABLE-US-00011 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.88159 | mm | 0.006 | printed | TABLE-US-00011 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 43.5354 deg, position 1 | 3.7 | mm | 0.074 | printed | TABLE-US-00011 or the text next to it |
| f_2 | focal length | position 2 | 24.7213 | mm | 0.0989 | printed | TABLE-US-00011 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.87858 | mm | 0.0124 | printed | TABLE-US-00011 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 8.9679 deg, position 2 | 3.9 | mm | 0.078 | printed | TABLE-US-00011 or the text next to it |
| f_3 | focal length | position 3 | 169.9977 | mm | 0.68 | printed | TABLE-US-00011 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.94354 | mm | 0.085 | printed | TABLE-US-00011 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.302 deg, position 3 | 3.9 | mm | 0.078 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
