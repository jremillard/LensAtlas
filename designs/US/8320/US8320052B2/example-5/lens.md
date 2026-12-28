# Zoom lens, 13 elements, 14.32 to 41.13 mm, f/3.41 to 6.1

- lens: US8320052B2/example-5
- source: US8320052B2
- example: Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.32 to 41.13
- f_number: 3.41 to 6.1
- half_field_deg: 40.49 to 15.17
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image forming optical system and image pick up
apparatus using the same". It has 13 elements and 5 aspheric surfaces. The focal length is 14.32 to
41.13 mm at f/3.41 to 6.1, with a half field of 40.49 to 15.17 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d19 | d22 |
|---|---|---|---|---|---|---|
| 1 | 14.32 | 3.41 | 40.49 | 28.46 | 3.02 | 2.85 |
| 2 | 24.18 | 4.62 | 25.515 | 14.49 | 2.13 | 17.76 |
| 3 | 41.13 | 6.1 | 15.17 | 1 | 13.7 | 19.69 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 274.35 | 1.85 | 1.7725 / 49.6 | element 1 |
| 2 | 18.714 | 1.99 | air |  |
| 3 | 26.623 | 2 | 1.58313 / 59.38 | element 2 |
| 4 | 12.602 | 7 | air | asphere |
| 5 | 23.262 | 3 | 1.84666 / 23.78 | element 3 |
| 6 | 39.856 | d6 | air |  |
| 7 | -221.014 | 3.27 | 1.883 / 40.76 | element 4 |
| 8 | -44.875 | 1.04 | air |  |
| 9 | 15 | 3.5 | 1.497 / 81.54 | element 5, asphere |
| 10 | -65.546 | 1 | 1.91082 / 35.25 | element 6 |
| 11 | 177.982 | 1.12 | air |  |
| 12 | infinity | 4.71 | air | stop |
| 13 | 79.894 | 1 | 1.5927 / 35.31 | element 7 |
| 14 | 14.622 | 0.4 | air |  |
| 15 | 12.452 | 4.5 | 1.51823 / 58.9 | element 8 |
| 16 | -11.106 | 1 | 1.57099 / 50.8 | element 9 |
| 17 | 26.263 | 2.24 | air |  |
| 18 | 41.644 | 4.14 | 1.497 / 81.61 | element 10, asphere |
| 19 | -35.34 | d19 | air | asphere |
| 20 | 300 | 1 | 1.834 / 37.16 | element 11 |
| 21 | 28.527 | 0.55 | 1.634 / 22.88 | element 12 |
| 22 | 45.162 | d22 | air | asphere |
| 23 | -72.152 | 2.9 | 1.7859 / 44.2 | element 13 |
| 24 | -33.405 | 10 | air |  |
| 25 | infinity | 4.8 | 1.51633 / 64.14 |  |
| 26 | infinity | 1.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | -0.537 | -6.9267E-06 | -2.58094E-07 | 3.82201E-09 | -3.19383E-11 | 9.17709E-14 |
| 9 | -0.21 | 9.75486E-06 | 2.75955E-07 | -7.75648E-09 | 9.67231E-11 | 0 |
| 18 | -2.556 | -1.37717E-04 | -1.26386E-06 | -2.07794E-08 | 1.02702E-10 | 0 |
| 19 | 8.611 | -1.77705E-05 | -1.046E-06 | 2.31812E-10 | 0 | 0 |
| 22 | 0 | 9.6455E-06 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.32 | mm | 0.0573 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 24.18 | mm | 0.0967 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 41.13 | mm | 0.165 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
