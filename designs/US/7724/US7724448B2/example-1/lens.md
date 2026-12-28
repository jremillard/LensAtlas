# Zoom lens, 8 elements, 5.1 to 49.09 mm, f/5.99 to 11

- lens: US7724448B2/example-1
- source: US7724448B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.1 to 49.09
- f_number: 5.99 to 11
- half_field_deg: 38.6 to 4.79
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 8 elements and 8 aspheric surfaces. The focal length is 5.1 to 49.09 mm at f/5.99
to 11, with a half field of 38.6 to 4.79 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d8 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 5.1 | 5.99 | 38.6 | 0.3 | 8.57 | 1 | 6.82 |
| 2 | 14.75 | 9.26 | 14.805 | 3.9 | 3.52 | 7.02 | 9.24 |
| 3 | 49.09 | 11 | 4.785 | 10.91 | 0.49 | 14.19 | 2.95 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.349 | 0.5 | 1.94595 / 17.98 | element 1 |
| 2 | 11.357 | 3.5 | 1.7725 / 49.6 | element 2 |
| 3 | 363.846 | d3 | air | asphere |
| 4 | -8871.915 | 0.5 | 1.83481 / 42.71 | element 3, asphere |
| 5 | 5.391 | 1.65 | air | asphere |
| 6 | 16.952 | 1.5 | 1.94595 / 17.98 | element 4 |
| 7 | -20.046 | 0.5 | 1.7725 / 49.6 | element 5 |
| 8 | 7.09 | d8 | air | asphere |
| 9 | infinity | 0.3 | air | stop |
| 10 | 2.885 | 1.5 | 1.497 / 81.54 | element 6, asphere |
| 11 | -16.218 | 0.1 | air | asphere |
| 12 | 3.814 | 0.5 | 2.0017 / 20.64 | element 7 |
| 13 | 2.544 | d13 | air | asphere |
| 14 | -9.459 | 1.5 | 1.7432 / 49.34 | element 8 |
| 15 | -6.453 | d15 | air | asphere |
| 16 | infinity | 0.4 | 1.54771 / 62.84 |  |
| 17 | infinity | 0.5 | air |  |
| 18 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 19 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.59428E-05 | 9.09943E-08 | 0 | 0 |
| 4 | 0 | 9.06376E-04 | -3.82527E-05 | 7.08506E-07 | -4.78046E-09 |
| 5 | 0 | 2.02837E-03 | 8.05374E-05 | -8.42827E-08 | -6.53433E-09 |
| 8 | 0 | -2.12944E-03 | -1.32698E-05 | 1.19902E-06 | -5.66577E-09 |
| 10 | 0 | -1.49814E-03 | -1.54456E-04 | -4.31939E-06 | -6.9811E-08 |
| 11 | 0 | 4.41037E-03 | -2.49679E-07 | 3.44841E-06 | -2.95705E-08 |
| 13 | 0 | 7.23212E-04 | 3.44135E-04 | 0 | 0 |
| 15 | 0 | 3E-05 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.1 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 8.33 | mm | 0.0333 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.6 deg, position 1 | 3.88 | mm | 0.0776 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 14.75 | mm | 0.059 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 10.69 | mm | 0.0428 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 49.09 | mm | 0.196 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.42 | mm | 0.0245 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
