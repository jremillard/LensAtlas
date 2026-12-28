# Zoom lens, 17 elements, 24.7 to 68 mm, f/3.43 to 4.12

- lens: US8970967B2/example-2
- source: US8970967B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.7 to 68
- f_number: 3.43 to 4.12
- half_field_deg: 41.22 to 17.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens, image-pickup apparatus having the
same, and image projection apparatus having the same". It has 17 elements and 2 aspheric surfaces.
The focal length is 24.7 to 68 mm at f/3.43 to 4.12, with a half field of 41.22 to 17.65 degrees.
The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d13 | d20 | d25 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 24.7 | 3.43 | 41.22 | 56.93 | 4.22 | 16.9 | -0.05 | 4.01 |
| 2 | 37.34 | 3.66 | 30.09 | 28.76 | 8.36 | 12.16 | 3.11 | 11.06 |
| 3 | 68 | 4.12 | 17.65 | 4.16 | 20.23 | -0.3 | 9.92 | 14.46 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 184.61 | 2.5 | 1.7725 / 49.6 | element 1, asphere |
| 2 | 33.433 | 12.73 | air |  |
| 3 | -167.246 | 2.3 | 1.7725 / 49.6 | element 2 |
| 4 | 105.61 | 0.18 | 1.61937 / 19.2 | element 3 |
| 5 | 62.389 | 4.59 | 1.92286 / 18.9 | element 4 |
| 6 | 178.037 | d6 | air |  |
| 7 | 904.178 | 1.9 | 1.80518 / 25.4 | element 5 |
| 8 | 51.491 | 6.48 | 1.7725 / 49.6 | element 6 |
| 9 | -132.108 | 0.15 | air |  |
| 10 | 89.842 | 3.92 | 1.83481 / 42.7 | element 7 |
| 11 | -723.693 | 0.15 | air |  |
| 12 | 43.869 | 5.25 | 1.6968 / 55.5 | element 8 |
| 13 | 484.593 | d13 | air |  |
| 14 | infinity | 2.21 | air | stop |
| 15 | -122.925 | 1.3 | 1.883 / 40.8 | element 9 |
| 16 | 44.454 | 2.19 | air |  |
| 17 | -109.062 | 1.3 | 1.71999 / 50.2 | element 10 |
| 18 | 38.624 | 2.48 | 1.80518 / 25.4 | element 11 |
| 19 | -106.734 | 0.69 | air |  |
| 20 | infinity | d20 | air |  |
| 21 | 121.354 | 1.3 | 1.84666 / 23.9 | element 12 |
| 22 | 26.451 | 4.23 | 1.497 / 81.5 | element 13 |
| 23 | -63.654 | 0.15 | air |  |
| 24 | 34.07 | 4.19 | 1.6516 / 58.5 | element 14 |
| 25 | -150.671 | d25 | air |  |
| 26 | 302.906 | 2.65 | 1.84666 / 23.9 | element 15 |
| 27 | -47.343 | 0.21 | air |  |
| 28 | -50.272 | 1.2 | 1.834 / 37.2 | element 16 |
| 29 | 26.891 | d29 | air |  |
| 30 | 62.832 | 4.68 | 1.58313 / 59.4 | element 17 |
| 31 | -100.352 | 40.33 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 1.30907E-06 | 4.09149E-10 | -1.26586E-12 | 1.24314E-15 | -4.49322E-19 |
| 31 | 0 | -3.19475E-07 | -9.95606E-09 | 5.99583E-11 | -1.90767E-13 | 2.31903E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.7 | mm | 0.0988 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 40.33 | mm | 0.161 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.22 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 37.34 | mm | 0.149 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 40.33 | mm | 0.161 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 30.09 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 40.33 | mm | 0.161 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 17.65 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 20.8283): the printed height is that without distortion.
