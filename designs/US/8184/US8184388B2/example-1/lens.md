# Zoom lens, 10 elements, 6.501 to 31.03 mm, f/3.3 to 5.01

- lens: US8184388B2/example-1
- source: US8184388B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.501 to 31.03
- f_number: 3.3 to 5.01
- half_field_deg: 33.29 to 6.94
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image forming optical system and electronic
image pickup apparatus using the same". It has 10 elements and 6 aspheric surfaces. The focal length
is 6.501 to 31.03 mm at f/3.3 to 5.01, with a half field of 33.29 to 6.94 degrees. The table gives 3
positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d8 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 6.5006 | 3.3 | 33.287 | 0.41 | 8.25545 | 3.83726 | 3.25434 |
| 2 | 14.0234 | 4.4958 | 15.3545 | 4.53037 | 4.24283 | 9.10952 | 2.86803 |
| 3 | 31.03 | 5.0148 | 6.94085 | 10.42393 | 0.71425 | 11.2303 | 3.01406 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.2504 | 0.8 | 1.84666 / 23.78 | element 1 |
| 2 | 10.8388 | 3.07 | 1.58233 / 59.3 | element 2 |
| 3 | -88.3149 | d3 | air | asphere |
| 4 | -16.6948 | 0.7 | 1.52542 / 55.78 | element 3, asphere |
| 5 | 6.988 | 3.0592 | air | asphere |
| 6 | -5.8768 | 0.41 | 1.61772 / 49.81 | element 4 |
| 7 | 663.1573 | 1.1112 | 1.92286 / 18.9 | element 5 |
| 8 | -16.703 | d8 | air |  |
| 9 | infinity | -0.1 | air | stop |
| 10 | 5.7757 | 2.2435 | 1.58233 / 59.3 | element 6, asphere |
| 11 | -13.3999 | 0.2 | air | asphere |
| 12 | 4.6926 | 1.2413 | 1.48749 / 70.23 | element 7 |
| 13 | 5.6412 | 0.434 | 1.63387 / 23.38 | element 8 |
| 14 | 9.5034 | 0.4 | 1.92286 / 18.9 | element 9 |
| 15 | 3.4881 | d15 | air |  |
| 16 | 47.4492 | 1.9 | 1.53113 / 55.8 | element 10, asphere |
| 17 | -12.1485 | d17 | air |  |
| 18 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 19 | infinity | 0.5 | air |  |
| 20 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -8.3595 | 6.777E-06 | 4.8987E-07 | -1.1193E-08 | 8.2773E-11 |
| 4 | -71.6612 | -3.4631E-04 | 4.1685E-05 | -1.0511E-06 | 9.8078E-09 |
| 5 | 0.1289 | 9.9969E-04 | -1.0694E-04 | 1.1147E-05 | -2.1862E-07 |
| 10 | -4.1034 | 2.5993E-03 | -1.2324E-04 | 2.5923E-05 | -1.5674E-06 |
| 11 | 5.0838 | 1.6134E-03 | -3.4491E-05 | 2.3294E-05 | -1.3404E-06 |
| 16 | -1639.3391 | 1.1542E-03 | -1.0583E-04 | 6.0609E-06 | -1.3707E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.5006 | mm | 0.026 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.0138 | mm | 0.0201 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.287 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 14.0234 | mm | 0.0561 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.6275 | mm | 0.0185 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 15.3545 deg, position 2 | 3.84 | mm | 0.0768 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 31.03 | mm | 0.124 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.7736 | mm | 0.0191 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 6.94085 deg, position 3 | 3.84 | mm | 0.0768 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
