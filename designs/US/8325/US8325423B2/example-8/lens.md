# Zoom lens, 11 elements, 6.07 to 18.78 mm, f/1.85 to 2.43

- lens: US8325423B2/example-8
- source: US8325423B2
- example: Numerical Example 8, TABLE-US-00008 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 6.07 to 18.78
- f_number: 1.85 to 2.43
- half_field_deg: 38.98 to 13.71
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and image pickup apparatus
using the same". It has 11 elements and 6 aspheric surfaces. The focal length is 6.07 to 18.78 mm at
f/1.85 to 2.43, with a half field of 38.98 to 13.71 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d19 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 6.07 | 1.85 | 38.98 | 0.63 | 21.1 | 4.58 | 3.51 |
| 2 | 12.74 | 2.18 | 19.845 | 7.89 | 6.33 | 7.19 | 5.51 |
| 3 | 23.52 | 2.61 | 10.89 | 15.9 | 1.39 | 13.55 | 4.26 |
| 4 | 8.22 | 1.96 | 29.66 | 3.36 | 13.62 | 5.18 | 4.47 |
| 5 | 18.78 | 2.43 | 13.71 | 12.57 | 2.26 | 10.42 | 5.68 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.65 | 1 | 1.94595 / 17.98 | element 1 |
| 2 | 25.397 | 3.62 | 1.816 / 46.62 | element 2 |
| 3 | 179.536 | d3 | air |  |
| 4 | 69.45 | 1 | 1.883 / 40.76 | element 3 |
| 5 | 8.584 | 3.91 | air |  |
| 6 | 151.215 | 0.8 | 1.58313 / 59.38 | element 4, asphere |
| 7 | 13.194 | 2.66 | air | asphere |
| 8 | 25.436 | 1.65 | 1.92286 / 20.88 | element 5 |
| 9 | 272.152 | d9 | air |  |
| 10 | infinity | 0.5 | air | stop |
| 11 | 13.592 | 2.27 | 1.7432 / 49.34 | element 6, asphere |
| 12 | -48.258 | 0 | air | asphere |
| 13 | infinity | 0.1 | air |  |
| 14 | 6.86 | 2.68 | 1.497 / 81.54 | element 7 |
| 15 | 17.551 | 0.59 | 1.7552 / 27.51 | element 8 |
| 16 | 5.593 | 1.95 | air |  |
| 17 | -20.066 | 0.6 | 1.92286 / 20.88 | element 9 |
| 18 | -80.822 | 2 | 1.58313 / 59.38 | element 10 |
| 19 | -10.406 | d19 | air | asphere |
| 20 | 11.944 | 2.62 | 1.497 / 81.54 | element 11, asphere |
| 21 | 84.174 | d21 | air |  |
| 22 | infinity | 0.5 | 1.54771 / 62.84 |  |
| 23 | infinity | 0.5 | air |  |
| 24 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 25 | infinity | 1.02 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -4.4723E-04 | 1.02657E-05 | -1.5372E-07 | 7.29943E-10 |
| 7 | 0 | -6.03831E-04 | 1.14883E-05 | -2.01411E-07 | 1.19791E-09 |
| 11 | 0 | -1.43577E-05 | -5.53403E-07 | -8.85897E-09 | 0 |
| 12 | 0 | 8.95102E-05 | -1.03207E-06 | 0 | 0 |
| 19 | 0 | 8.70021E-05 | 3.84489E-07 | -1.40489E-08 | 0 |
| 20 | 0 | -2.65103E-06 | 1.62547E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.07 | mm | 0.0243 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 12.74 | mm | 0.051 | printed | TABLE-US-00008 or the text next to it |
| f_3 | focal length | position 3 | 23.52 | mm | 0.0941 | printed | TABLE-US-00008 or the text next to it |
| f_4 | focal length | position 4 | 8.22 | mm | 0.0329 | printed | TABLE-US-00008 or the text next to it |
| f_5 | focal length | position 5 | 18.78 | mm | 0.0751 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
