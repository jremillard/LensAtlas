# Zoom lens, 10 elements, 6.511 to 31.024 mm, f/3.3 to 4.98

- lens: US8184388B2/example-2
- source: US8184388B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.511 to 31.024
- f_number: 3.3 to 4.98
- half_field_deg: 33.23 to 6.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image forming optical system and electronic
image pickup apparatus using the same". It has 10 elements and 6 aspheric surfaces. The focal length
is 6.511 to 31.024 mm at f/3.3 to 4.98, with a half field of 33.23 to 6.9 degrees. The table gives 3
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
| 1 | 6.5107 | 3.3 | 33.23145 | 0.41 | 8.9327 | 3.83008 | 3.16438 |
| 2 | 14.0231 | 4.4929 | 15.302 | 4.49216 | 4.69206 | 9.02604 | 2.78514 |
| 3 | 31.0245 | 4.9756 | 6.9012 | 10.39507 | 0.87485 | 10.96032 | 3.03798 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.2647 | 0.8 | 1.84666 / 23.78 | element 1 |
| 2 | 10.2219 | 3.07 | 1.58233 / 59.3 | element 2 |
| 3 | -161.1296 | d3 | air | asphere |
| 4 | -15.1051 | 0.7 | 1.52542 / 55.78 | element 3, asphere |
| 5 | 7.4083 | 2.9508 | air | asphere |
| 6 | -6.0769 | 0.41 | 1.61772 / 49.81 | element 4 |
| 7 | 500.899 | 1.1588 | 1.92286 / 18.9 | element 5 |
| 8 | -16.9559 | d8 | air |  |
| 9 | infinity | -0.1 | air | stop |
| 10 | 6.3877 | 2.2469 | 1.58233 / 59.3 | element 6, asphere |
| 11 | -14.9638 | 0.2 | air | asphere |
| 12 | 4.1096 | 1.4407 | 1.48749 / 70.23 | element 7 |
| 13 | 4.696 | 0.4076 | 1.63387 / 23.38 | element 8 |
| 14 | 7.0395 | 0.4 | 2.14352 / 17.77 | element 9 |
| 15 | 3.4743 | d15 | air |  |
| 16 | 60.0684 | 1.9 | 1.53113 / 55.8 | element 10, asphere |
| 17 | -10.814 | d17 | air |  |
| 18 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 19 | infinity | 0.5 | air |  |
| 20 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -8.3595 | 5.9814E-06 | 4.99E-07 | -1.1886E-08 | 9.183E-11 |
| 4 | -71.6612 | 1.2045E-06 | 1.3605E-05 | -7.642E-08 | -2.4071E-09 |
| 5 | 0.1289 | 1.9812E-03 | -1.7716E-04 | 1.2918E-05 | -1.7889E-07 |
| 10 | -4.1034 | 2.3755E-03 | -5.9586E-05 | 2.2516E-05 | -1.287E-06 |
| 11 | 5.0838 | 1.8011E-03 | 1.1463E-05 | 1.8524E-05 | -5.6828E-07 |
| 16 | -3737.5621 | 8.8071E-04 | -1.0053E-04 | 6.3827E-06 | -1.5565E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.5107 | mm | 0.026 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.9239 | mm | 0.0197 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.23145 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 14.0231 | mm | 0.0561 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.5446 | mm | 0.0182 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 15.302 deg, position 2 | 3.84 | mm | 0.0768 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 31.0245 | mm | 0.124 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.7975 | mm | 0.0192 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 6.9012 deg, position 3 | 3.84 | mm | 0.0768 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
