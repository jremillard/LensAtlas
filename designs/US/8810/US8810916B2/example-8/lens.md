# Zoom lens, 13 elements, 8.75 to 84.01 mm, f/4.05 to 8.11

- lens: US8810916B2/example-8
- source: US8810916B2
- example: Example 8, TABLE-US-00008 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.75 to 84.01
- f_number: 4.05 to 8.11
- half_field_deg: 34.01 to 3.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image pickup apparatus". It has 13 elements and
5 aspheric surfaces. The focal length is 8.75 to 84.01 mm at f/4.05 to 8.11, with a half field of
34.01 to 3.7 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d8 | d11 | d18 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 8.75 | 4.05 | 34.005 | 0.4 | 8.11 | 11.62 | 2.04 | 1.7 |
| 2 | 27.12 | 6.1 | 11 | 6.15 | 4.33 | 4.48 | 3.52 | 5.38 |
| 3 | 84.01 | 8.11 | 3.7 | 10.62 | 0.53 | 0.32 | 3.34 | 9.06 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.594 | 0.69 | 1.94595 / 17.98 | element 1, asphere |
| 2 | 11.54 | 2.15 | 1.7725 / 49.6 | element 2 |
| 3 | -997.547 | d3 | air |  |
| 4 | -101.65 | 0.63 | 1.90366 / 31.32 | element 3 |
| 5 | 8.413 | 1.58 | air |  |
| 6 | -13.145 | 0.63 | 1.83481 / 42.71 | element 4 |
| 7 | 6.44 | 1.45 | 1.94595 / 17.98 | element 5 |
| 8 | 32.04 | d8 | air |  |
| 9 | infinity | 0.63 | air | stop |
| 10 | 15.206 | 1.11 | 1.497 / 81.54 | element 6, asphere |
| 11 | -27.452 | d11 | air |  |
| 12 | 5.473 | 2.83 | 1.497 / 81.54 | element 7, asphere |
| 13 | -33.033 | 0.92 | air | asphere |
| 14 | 11.128 | 0.63 | 1.84666 / 23.78 | element 8 |
| 15 | 5.638 | 0.87 | air |  |
| 16 | 9.831 | 2.86 | 1.74077 / 27.79 | element 9 |
| 17 | -3.776 | 0.63 | 2.00069 / 25.46 | element 10 |
| 18 | -128.268 | d18 | air |  |
| 19 | 287.254 | 2.09 | 1.76182 / 26.52 | element 11 |
| 20 | -4.276 | 0.63 | 1.883 / 40.76 | element 12 |
| 21 | 9.853 | d21 | air |  |
| 22 | 91.052 | 2.56 | 1.52542 / 55.78 | element 13 |
| 23 | -12.008 | 0.32 | air | asphere |
| 24 | infinity | 1.12 | 1.51633 / 64.14 |  |
| 25 | infinity | 1.18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -1.04802E-05 | -4.61797E-08 | 5.36627E-12 |
| 10 | 1 | -1.61099E-04 | -2.44514E-06 | 0 |
| 12 | 0 | -3.10412E-04 | -2.85562E-07 | -1.21562E-07 |
| 13 | 0 | 1.53258E-04 | 9.16443E-06 | 0 |
| 23 | 0 | -2.15618E-04 | -2.61252E-06 | 6.02795E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.75 | mm | 0.035 | printed | TABLE-US-00008 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 34.005 deg, position 1 | 5.4 | mm | 0.108 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 27.12 | mm | 0.108 | printed | TABLE-US-00008 or the text next to it |
| f_3 | focal length | position 3 | 84.01 | mm | 0.336 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
