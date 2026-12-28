# Zoom lens, 9 elements, 6.46 to 18.61 mm, f/3.18 to 6

- lens: US7859765B2/example-3
- source: US7859765B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.46 to 18.61
- f_number: 3.18 to 6
- half_field_deg: 33.37 to 11.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 9 elements and 7 aspheric surfaces. The focal length is 6.46 to 18.61 mm at
f/3.18 to 6, with a half field of 33.37 to 11.05 degrees. The table gives 3 positions.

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
| 1 | 6.46 | 3.18 | 33.37 | 0.6 | 11.82 | 8.02 | 1.03 |
| 2 | 10.9 | 4.24 | 18.83 | 3.23 | 5.51 | 6.42 | 6.31 |
| 3 | 18.61 | 6 | 11.05 | 0.6 | 1.5 | 5.44 | 13.93 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -10.666 | 7.2 | 1.883 / 40.76 | element 1, asphere |
| 2 | infinity | 0.2 | air |  |
| 3 | 42.875 | 1.5 | 1.8061 / 40.92 | element 2, asphere |
| 4 | -19.626 | d4 | air | asphere |
| 5 | -10.516 | 0.8 | 1.883 / 40.76 | element 3 |
| 6 | 13.808 | 1.54 | 1.82114 / 24.06 | element 4 |
| 7 | -33.671 | d7 | air | asphere |
| 8 | infinity | -0.5 | air | stop |
| 9 | 5.114 | 2.3 | 1.58313 / 59.38 | element 5, asphere |
| 10 | 23.448 | 0.58 | 1.84666 / 23.78 | element 6 |
| 11 | 7.427 | 2.5 | 1.59201 / 67.02 | element 7 |
| 12 | -100.639 | d12 | air | asphere |
| 13 | 59.53 | 1 | 1.497 / 81.54 | element 8 |
| 14 | -56.357 | 0.7 | air |  |
| 15 | -9.457 | 1.2 | 1.497 / 81.54 | element 9, asphere |
| 16 | -54.366 | d16 | air |  |
| 17 | infinity | 0.4 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -5.642 | 1.74468E-04 | -9.25278E-07 | 3.88088E-08 | -7.40724E-10 |
| 3 | 0 | -1.27036E-03 | -3.1126E-05 | -8.83439E-07 | 0 |
| 4 | 0 | -8.02474E-04 | -3.1697E-05 | -9.15728E-08 | 1.44356E-09 |
| 7 | 0 | -8.79701E-05 | 1.93385E-06 | -2.39948E-07 | 1.33126E-08 |
| 9 | 0 | -1.80618E-04 | 4.46534E-07 | 3.40266E-07 | 0 |
| 12 | 0 | 1.77865E-03 | 3.53295E-05 | 8.80257E-06 | 0 |
| 15 | -11.971 | -1.7741E-03 | 9.02388E-05 | -4.31984E-06 | 9.59109E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.46 | mm | 0.0258 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 1.62 | mm | 0.00648 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.37 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 10.9 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 6.9 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 18.61 | mm | 0.0744 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 14.52 | mm | 0.0581 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
