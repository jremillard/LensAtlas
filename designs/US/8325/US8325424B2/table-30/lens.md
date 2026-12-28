# Zoom lens, 8 elements, 5.168 to 24.323 mm, f/3.27 to 6.18

- lens: US8325424B2/table-30
- source: US8325424B2
- example: Table 30, TABLE-US-00030 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.168 to 24.323
- f_number: 3.27 to 6.18
- half_field_deg: 38.25 to 8.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 8 elements and 4 aspheric surfaces. The focal length is 5.168 to 24.323 mm at f/3.27 to 6.18,
with a half field of 38.25 to 8.95 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d7 | d13 | d15 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.1677 | 3.26552 | 38.2451 | 0.6 | 16.3737 | 2.4277 | 5.3218 | 0.492451 |
| 2 | 11.2241 | 3.95949 | 18.4933 | 9.2713 | 6.6282 | 5.096 | 6.0394 | 0.491232 |
| 3 | 24.3226 | 6.17921 | 8.9525 | 11.8247 | 1.3 | 17.3459 | 2.3979 | 0.493598 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.17398 | 0.8 | 1.84666 / 23.8 | element 1 |
| 2 | 23.2884 | 3.2 | 1.72916 / 54.7 | element 2 |
| 3 | 5217.683 | d3 | air |  |
| 4 | -101.2928 | 1.2 | 1.85976 / 40.6 | element 3, asphere |
| 5 | 5.588 | 1.94 | air | asphere |
| 6 | 8.3397 | 1.7 | 1.94595 / 18 | element 4 |
| 7 | 14.57504 | d7 | air |  |
| 8 | infinity | 0 | air | stop |
| 9 | 4.49421 | 2.5 | 1.77377 / 47.2 | element 5, asphere |
| 10 | 49.59507 | 0.4 | 1.80518 / 25.5 | element 6 |
| 11 | 4.00635 | 0.5 | air |  |
| 12 | 15.55736 | 1.8 | 1.72916 / 54.7 | element 7 |
| 13 | -14.61304 | d13 | air |  |
| 14 | 33.73569 | 1.8 | 1.58913 / 61.3 | element 8, asphere |
| 15 | -33.83382 | d15 | air |  |
| 16 | infinity | 1 | 1.5168 / 64.2 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 1.31031E-04 | -1.09009E-06 | 0 | 0 |
| 5 | -3.29074 | 2.12847E-03 | -4.41308E-05 | 1.38765E-06 | -1.96733E-08 |
| 9 | -0.335821 | -1.8798E-04 | 2.72768E-05 | -8.64444E-06 | 9.435E-07 |
| 14 | 0 | 6.36985E-05 | 2.61378E-06 | -4.23871E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.1677 | mm | 0.0207 | printed | TABLE-US-00030 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.49262 | mm | 0.006 | printed | TABLE-US-00030 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.2451 deg, position 1 | 3.83 | mm | 0.0766 | printed | TABLE-US-00030 or the text next to it |
| f_2 | focal length | position 2 | 11.2241 | mm | 0.0449 | printed | TABLE-US-00030 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.49148 | mm | 0.006 | printed | TABLE-US-00030 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 18.4933 deg, position 2 | 3.83 | mm | 0.0766 | printed | TABLE-US-00030 or the text next to it |
| f_3 | focal length | position 3 | 24.3226 | mm | 0.0973 | printed | TABLE-US-00030 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.49424 | mm | 0.0122 | printed | TABLE-US-00030 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 8.9525 deg, position 3 | 3.83 | mm | 0.0766 | printed | TABLE-US-00030 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
