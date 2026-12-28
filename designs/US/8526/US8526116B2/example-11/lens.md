# Zoom lens, 12 elements, 4.63 to 44.24 mm, f/3.97 to 7

- lens: US8526116B2/example-11
- source: US8526116B2
- example: Example 11, TABLE-US-00011 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.63 to 44.24
- f_number: 3.97 to 7
- half_field_deg: 40.76 to 5.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens with bent optical path and image
pickup apparatus using the same". It has 12 elements and 8 aspheric surfaces. The focal length is
4.63 to 44.24 mm at f/3.97 to 7, with a half field of 40.76 to 5.2 degrees. The table gives 3
positions.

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

| position | focal length | F-number | half field (deg) | d8 | d13 | d16 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.63 | 3.97 | 40.755 | 0.5 | 10.65 | 9.16 | 6.76 | 2.23 |
| 2 | 19.32 | 5.55 | 11.23 | 7.36 | 3.8 | 4.51 | 6.43 | 7.2 |
| 3 | 44.24 | 7 | 5.2 | 10.15 | 1 | 1.23 | 1.92 | 15 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 71.194 | 0.62 | 1.902 / 25.1 | element 1 |
| 2 | 11.844 | 2.73 | air | asphere |
| 3 | infinity | 11.97 | 2.00069 / 25.46 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 21.524 | 3.25 | 1.497 / 81.54 | element 2, asphere |
| 6 | -13.87 | 0.2 | air | asphere |
| 7 | 35.864 | 2.07 | 1.6968 / 55.53 | element 3 |
| 8 | -39.094 | d8 | air |  |
| 9 | -19.044 | 0.4 | 1.76802 / 49.24 | element 4, asphere |
| 10 | 6.099 | 1.3 | air | asphere |
| 11 | -17.782 | 0.5 | 1.883 / 40.76 | element 5 |
| 12 | 14.05 | 1.72 | 1.94595 / 17.98 | element 6 |
| 13 | -35.404 | d13 | air |  |
| 14 | infinity | 0.6 | air | stop |
| 15 | 6.857 | 1.45 | 1.58313 / 59.38 | element 7, asphere |
| 16 | 12.449 | d16 | air |  |
| 17 | 7.601 | 2.92 | 1.497 / 81.54 | element 8 |
| 18 | -28.563 | 0.5 | 1.90366 / 31.32 | element 9 |
| 19 | 12.457 | 0.2 | air |  |
| 20 | 10.745 | 2.1 | 1.52542 / 55.78 | element 10, asphere |
| 21 | -9.32 | d21 | air | asphere |
| 22 | 15.297 | 1.1 | 1.90366 / 31.32 | element 11 |
| 23 | 5.292 | d23 | air |  |
| 24 | 32.73 | 2.83 | 1.52542 / 55.78 | element 12 |
| 25 | -10.51 | 0.15 | air |  |
| 26 | infinity | 0.42 | 1.51633 / 64.14 |  |
| 27 | infinity | 0.5 | air |  |
| 28 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 29 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -4.467 | 4.19128E-04 | -2.47164E-06 | 3.81504E-08 |
| 5 | -3 | -1.9114E-05 | -7.15817E-07 | 5.76963E-09 |
| 6 | -0.08 | 3.31594E-05 | -6.59299E-07 | 2.84116E-09 |
| 9 | 0 | 1.45475E-04 | 0 | 0 |
| 10 | 0 | -6.03068E-04 | -8.00932E-06 | 0 |
| 15 | 0 | -3.28572E-04 | -5.0302E-06 | 0 |
| 20 | 0 | -6.90145E-04 | 0 | 0 |
| 21 | 0 | 2.97105E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.63 | mm | 0.0185 | printed | TABLE-US-00011 or the text next to it |
| f_2 | focal length | position 2 | 19.32 | mm | 0.0773 | printed | TABLE-US-00011 or the text next to it |
| f_3 | focal length | position 3 | 44.24 | mm | 0.177 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
