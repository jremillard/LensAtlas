# Zoom lens, 13 elements, 9.06 to 30.07 mm, f/1.65 to 2.47

- lens: US10921569B2/data-2
- source: US10921569B2
- example: Numerical Data 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.06 to 30.07
- f_number: 1.65 to 2.47
- half_field_deg: 36.48 to 14.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
13 elements and 5 aspheric surfaces. The focal length is 9.06 to 30.07 mm at f/1.65 to 2.47, with a
half field of 36.48 to 14.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d11 | d17 | d19 | d21 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 9.06 | 1.65 | 36.48 | 0.4 | 12.43 | 6.56 | 5.37 | 4.31 | 4.03 |
| 2 | 16.51 | 2.3 | 25.54 | 2.24 | 3.99 | 5.79 | 7.95 | 12.33 | 3.03 |
| 3 | 30.07 | 2.47 | 14.7 | 11.68 | 0.6 | 6.97 | 10.01 | 15 | 4.53 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.548 | 0.9 | 1.95906 / 17.5 | element 1 |
| 2 | 20.972 | 4.7 | 1.883 / 40.8 | element 2 |
| 3 | 151.994 | d3 | air |  |
| 4 | 49.372 | 0.75 | 1.85135 / 40.1 | element 3 |
| 5 | 8.655 | 4 | air | asphere |
| 6 | -27.602 | 0.55 | 1.883 / 40.8 | element 4 |
| 7 | 28.418 | 0.05 | air |  |
| 8 | 21.126 | 1.9 | 1.89286 / 20.4 | element 5 |
| 9 | -49.015 | 1.1 | air |  |
| 10 | -13.19 | 0.5 | 1.883 / 40.8 | element 6 |
| 11 | -26.015 | d11 | air |  |
| 12 | infinity | 0.25 | air | stop |
| 13 | 15.611 | 3.35 | 1.85135 / 40.1 | element 7, asphere |
| 14 | -40.367 | 0.05 | air | asphere |
| 15 | 19.822 | 2.25 | 1.59282 / 68.6 | element 8 |
| 16 | -130.985 | 0.45 | 1.85478 / 24.8 | element 9 |
| 17 | 11.816 | d17 | air |  |
| 18 | 68.218 | 2.62 | 1.6516 / 58.5 | element 10 |
| 19 | -19.995 | d19 | air |  |
| 20 | 34.953 | 2 | 1.4971 / 81.6 | element 11, asphere |
| 21 | -150.476 | d21 | air |  |
| 22 | -49.152 | 0.55 | 1.89286 / 20.4 | element 12 |
| 23 | 20.822 | 0.1 | air |  |
| 24 | 15.136 | 3.1 | 1.85135 / 40.1 | element 13, asphere |
| 25 | 265.261 | d25 | air |  |
| 26 | infinity | 1 | 1.51633 / 64.1 |  |
| 27 | infinity | 0.88 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | -2.43836E-05 | 2.50391E-07 | -7.76861E-09 |
| 13 | 0 | -3.99881E-05 | 2.05742E-07 | -2.32036E-09 |
| 14 | 0 | 5.75784E-05 | 3.95647E-08 | -1.91424E-09 |
| 20 | 0 | 1.17038E-06 | -1.22147E-08 | 1.04647E-10 |
| 24 | 0 | -5.49448E-05 | 1.69766E-07 | -1.57534E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.06 | mm | 0.0362 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.57 | mm | 0.0223 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 16.51 | mm | 0.066 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.57 | mm | 0.0183 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 30.07 | mm | 0.12 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 6.07 | mm | 0.0243 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
