# Zoom lens, 14 elements, 4.98 to 48 mm, f/3.94 to 6.72

- lens: US8526116B2/example-8
- source: US8526116B2
- example: Example 8, TABLE-US-00008 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.98 to 48
- f_number: 3.94 to 6.72
- half_field_deg: 40.01 to 4.68
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens with bent optical path and image
pickup apparatus using the same". It has 14 elements and 9 aspheric surfaces. The focal length is
4.98 to 48 mm at f/3.94 to 6.72, with a half field of 40.01 to 4.68 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d14 | d15 | d23 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.98 | 3.94 | 40.01 | 0.5 | 13.63 | 5.96 | 7.54 | 1.4 |
| 2 | 14.51 | 5.78 | 15.02 | 6.96 | 7.17 | 2.21 | 9.28 | 3.4 |
| 3 | 48 | 6.72 | 4.685 | 13.36 | 0.78 | 0.93 | 2.55 | 11.42 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -42.747 | 0.6 | 1.91082 / 35.25 | element 1 |
| 2 | 23.943 | 1.39 | air |  |
| 3 | infinity | 12.5 | 1.90366 / 31.32 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 33.481 | 2.58 | 1.4971 / 81.56 | element 2, asphere |
| 6 | -17.368 | 0.2 | air | asphere |
| 7 | 12.954 | 2.21 | 1.497 / 81.61 | element 3 |
| 8 | -1392.453 | d8 | air |  |
| 9 | 53.771 | 0.45 | 1.8061 / 40.88 | element 4, asphere |
| 10 | 4.139 | 2.54 | air | asphere |
| 11 | -8.289 | 0.4 | 1.7725 / 49.6 | element 5 |
| 12 | -21.707 | 0.2 | air |  |
| 13 | 20.111 | 1.29 | 1.92286 / 20.88 | element 6 |
| 14 | -30.027 | d14 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | 6.788 | 2.05 | 1.58313 / 59.38 | element 7, asphere |
| 17 | 28.602 | 0.2 | air | asphere |
| 18 | 9.382 | 2.24 | 1.51633 / 64.14 | element 8 |
| 19 | -8.664 | 0.41 | 1.804 / 46.57 | element 9 |
| 20 | 53.177 | 0.91 | air |  |
| 21 | 16.166 | 0.4 | 1.91082 / 35.25 | element 10 |
| 22 | 5.106 | 2.49 | 1.4971 / 81.56 | element 11 |
| 23 | -16.079 | d23 | air | asphere |
| 24 | -18.147 | 1.02 | 1.5927 / 35.31 | element 12 |
| 25 | -7.692 | 0.4 | 1.883 / 40.8 | element 13 |
| 26 | 40.447 | d26 | air |  |
| 27 | 25.99 | 2.08 | 1.53071 / 55.69 | element 14, asphere |
| 28 | -14.11 | 0.6 | air | asphere |
| 29 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 30 | infinity | 0.4 | air |  |
| 31 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 32 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | -4.85472E-05 | -2.76697E-07 | 1.62474E-09 |
| 6 | 0 | 5.41766E-06 | -2.92562E-07 | 6.96116E-10 |
| 9 | 0 | -3.24125E-04 | -1.29326E-05 | 5.07407E-07 |
| 10 | 0 | -1.31262E-03 | -4.50253E-05 | -5.07424E-06 |
| 16 | 0 | -3.12822E-07 | -1.44759E-05 | 5.33715E-07 |
| 17 | 0 | 6.4075E-05 | -2.36056E-05 | 7.58035E-07 |
| 23 | 0 | 7.90058E-04 | 2.67963E-05 | 1.04453E-06 |
| 27 | 0 | -1.15807E-03 | 1.2102E-04 | -4.32818E-06 |
| 28 | 0 | -7.12582E-04 | 1.27701E-04 | -4.79005E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.98 | mm | 0.0199 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 14.51 | mm | 0.058 | printed | TABLE-US-00008 or the text next to it |
| f_3 | focal length | position 3 | 48 | mm | 0.192 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
