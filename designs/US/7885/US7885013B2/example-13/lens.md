# Zoom lens, 9 elements, 5.1 to 49.21 mm, f/3.27 to 6

- lens: US7885013B2/example-13
- source: US7885013B2
- example: Example 13, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 5.1 to 49.21
- f_number: 3.27 to 6
- half_field_deg: 40.63 to 4.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 9 elements and 8 aspheric surfaces. The focal length is 5.1 to 49.21 mm at f/3.27
to 6, with a half field of 40.63 to 4.5 degrees. The table gives 5 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d8 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 5.1 | 3.27 | 40.63 | 0.18 | 16.03 | 3.02 | 3.98 |
| 2 | 8.78 | 4.19 | 23.79 | 3.45 | 12.17 | 8.04 | 3.42 |
| 3 | 15.75 | 4.94 | 13.56 | 8.37 | 8.49 | 11.65 | 3.8 |
| 4 | 28.21 | 5.67 | 7.76 | 12.76 | 5.69 | 15.2 | 3.38 |
| 5 | 49.21 | 6 | 4.495 | 16.18 | 1.76 | 16.64 | 3.09 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.09 | 0.8 | 2.0017 / 20.64 | element 1 |
| 2 | 16.881 | 3.62 | 1.7725 / 49.6 | element 2 |
| 3 | -237.72 | d3 | air | asphere |
| 4 | 19139.546 | 0.8 | 1.83481 / 42.71 | element 3, asphere |
| 5 | 7.022 | 2.48 | air | asphere |
| 6 | -246.009 | 1.43 | 2.10225 / 16.79 | element 4 |
| 7 | -18.939 | 0.8 | 1.83481 / 42.71 | element 5 |
| 8 | 36.202 | d8 | air | asphere |
| 9 | infinity | 0.3 | air | stop |
| 10 | 5.737 | 2.49 | 1.6935 / 53.21 | element 6, asphere |
| 11 | -75.021 | 0.37 | air | asphere |
| 12 | 7.276 | 1.46 | 1.6516 / 58.55 | element 7 |
| 13 | 6.906 | 0.79 | 2.10225 / 16.79 | element 8 |
| 14 | 3.848 | d14 | air |  |
| 15 | 33.027 | 2.99 | 1.7433 / 49.33 | element 9, asphere |
| 16 | -13.749 | d16 | air | asphere |
| 17 | infinity | 0.4 | 1.54771 / 62.84 |  |
| 18 | infinity | 0.5 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 6.30333E-06 | 2.48277E-09 | -1.15085E-10 | 5.00853E-13 |
| 4 | 9.661 | -6.45703E-05 | -3.41266E-07 | 2.96809E-08 | -2.94996E-10 |
| 5 | 0.42 | 2.39561E-05 | 4.75914E-06 | -4.61329E-07 | 1.26489E-08 |
| 8 | -1.493 | -3.85138E-04 | -1.26117E-06 | 6.50838E-09 | -5.27597E-09 |
| 10 | 1.007 | -7.28139E-04 | -8.13409E-06 | -1.80592E-06 | 1.36333E-07 |
| 11 | -10.317 | 9.53729E-04 | 4.31457E-05 | -1.37217E-06 | 6.57763E-07 |
| 15 | 0 | 4.17738E-05 | -1.04874E-06 | 0 | 0 |
| 16 | 0 | 1.13058E-04 | -2.39178E-06 | 2.38835E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.1 | mm | 0.051 | printed | TABLE-US-00013 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.44 | mm | 0.0218 | printed | TABLE-US-00013 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.63 deg, position 1 | 3.88 | mm | 0.0776 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 8.78 | mm | 0.0351 | printed | TABLE-US-00013 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.88 | mm | 0.0195 | printed | TABLE-US-00013 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 23.79 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 15.75 | mm | 0.063 | printed | TABLE-US-00013 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.26 | mm | 0.021 | printed | TABLE-US-00013 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 13.56 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00013 or the text next to it |
| f_4 | focal length | position 4 | 28.21 | mm | 0.113 | printed | TABLE-US-00013 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 4.84 | mm | 0.0194 | printed | TABLE-US-00013 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 7.76 deg, position 4 | 3.88 | mm | 0.0776 | printed | TABLE-US-00013 or the text next to it |
| f_5 | focal length | position 5 | 49.21 | mm | 0.197 | printed | TABLE-US-00013 or the text next to it |
| bf_5 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 5 | 4.54 | mm | 0.0246 | printed | TABLE-US-00013 or the text next to it |
| ih_5 | image height of the chief ray, magnitude | 4.495 deg, position 5 | 3.88 | mm | 0.0776 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `bf_5` (calculated 4.51463): printed BF differs from the paraxial focus of the
  printed spaces by up to 0.07 mm (printed BF equals the sum of the image-side spaces, lens file
  matches the table).
