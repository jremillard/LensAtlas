# Zoom lens, 9 elements, 6.46 to 18.61 mm, f/3.09 to 6

- lens: US7859765B2/example-5
- source: US7859765B2
- example: Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.46 to 18.61
- f_number: 3.09 to 6
- half_field_deg: 33.31 to 11.04
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 9 elements and 7 aspheric surfaces. The focal length is 6.46 to 18.61 mm at
f/3.09 to 6, with a half field of 33.31 to 11.04 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d7 | d12 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 6.46 | 3.09 | 33.315 | 0.6 | 11.48 | 7.6 | 1.43 |
| 2 | 10.9 | 4.23 | 18.82 | 3.14 | 5.26 | 6.32 | 6.38 |
| 3 | 18.61 | 6 | 11.035 | 0.6 | 1.5 | 5.59 | 13.42 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -11.583 | 7.4 | 1.90366 / 31.32 | element 1, asphere |
| 2 | infinity | 0.4 | air |  |
| 3 | -436.681 | 1.5 | 1.7552 / 27.51 | element 2, asphere |
| 4 | -14.913 | d4 | air | asphere |
| 5 | -10.244 | 0.8 | 1.883 / 40.76 | element 3 |
| 6 | 20.03 | 1.54 | 1.82114 / 24.06 | element 4 |
| 7 | -25.471 | d7 | air | asphere |
| 8 | infinity | -0.5 | air | stop |
| 9 | 5.44 | 2.3 | 1.58313 / 59.38 | element 5, asphere |
| 10 | 36.6 | 0.58 | 1.84666 / 23.78 | element 6 |
| 11 | 8.535 | 2.5 | 1.59201 / 67.02 | element 7 |
| 12 | -34.209 | d12 | air | asphere |
| 13 | -61.84 | 1.6 | 1.497 / 81.54 | element 8 |
| 14 | -16.411 | 0.7 | air |  |
| 15 | -7.459 | 0.6 | 1.53996 / 59.46 | element 9, asphere |
| 16 | -58.332 | d16 | air |  |
| 17 | infinity | 0.4 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.34 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -7.12 | 6.91729E-05 | 3.81177E-07 | 8.49052E-08 | -1.93952E-09 |
| 3 | 0 | -1.64212E-03 | -3.39862E-05 | -1.11973E-06 | 0 |
| 4 | 0 | -1.12011E-03 | -2.95328E-05 | -4.30068E-08 | -3.29865E-09 |
| 7 | 0 | -5.1304E-05 | -1.65894E-06 | 1.31797E-08 | 8.5736E-09 |
| 9 | 0 | -1.71801E-04 | -7.56342E-07 | 5.13068E-07 | 0 |
| 12 | 0 | 1.37457E-03 | 1.95338E-05 | 5.13111E-06 | 0 |
| 15 | -8.443 | -2.51401E-03 | 1.13928E-04 | -4.62845E-06 | 5.61581E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.46 | mm | 0.0258 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 2.04 | mm | 0.00816 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.315 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 10.9 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 6.99 | mm | 0.028 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 18.61 | mm | 0.0744 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 14.02 | mm | 0.0561 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
