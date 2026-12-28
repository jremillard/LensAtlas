# Zoom lens, 10 elements, 5.2 to 35 mm, f/2.9 to 5.8

- lens: US7911708B2/example-6
- source: US7911708B2
- example: Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.2 to 35
- f_number: 2.9 to 5.8
- half_field_deg: 39.27 to 6.53
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens and optical apparatus and method for
manufacturing thereof". It has 10 elements and 4 aspheric surfaces. The focal length is 5.2 to 35 mm
at f/2.9 to 5.8, with a half field of 39.27 to 6.53 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d18 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 5.2 | 2.9 | 39.27 | 0.83822 | 8.49164 | 3.33154 | 1.98878 |
| 2 | 15 | 4.2 | 14.79 | 12.69829 | 2.26178 | 1.73374 | 9.21679 |
| 3 | 35 | 5.8 | 6.53 | 23.53397 | 0.68535 | 12.4617 | 7.74807 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.658 | 0.9 | 1.90366 / 31.31 | element 1 |
| 2 | 16.7546 | 3.6 | 1.603 / 65.47 | element 2 |
| 3 | 173.7135 | d3 | air |  |
| 4 | 21.9913 | 0.8 | 1.85135 / 40.1 | element 3, asphere |
| 5 | 5.0876 | 3.2 | air |  |
| 6 | -6.8073 | 0.7 | 1.755 / 52.29 | element 4 |
| 7 | 21.2947 | 0.3 | air |  |
| 8 | 8.0515 | 1.5 | 1.82114 / 24.06 | element 5 |
| 9 | 209.2176 | d9 | air | asphere |
| 10 | infinity | 0.3 | air | stop |
| 11 | 4.8173 | 1.7 | 1.7433 / 49.32 | element 6, asphere |
| 12 | 10.9922 | 0.1 | air |  |
| 13 | 6.8149 | 0.8 | 1.90366 / 31.31 | element 7 |
| 14 | 2.8338 | 3.1 | 1.59201 / 67.05 | element 8 |
| 15 | -25.9491 | 0.3 | air | asphere |
| 16 | infinity | 0.7 | air |  |
| 17 | 18.7998 | 0.7 | 1.883 / 40.77 | element 9 |
| 18 | 9.218 | d18 | air |  |
| 19 | 11.1802 | 1.2 | 1.5168 / 64.12 | element 10 |
| 20 | 28.5786 | d20 | air |  |
| 21 | infinity | 0.8 | 1.5168 / 64.12 |  |
| 22 | infinity | 0.5 | air |  |
| 23 | infinity | 0.5 | 1.5168 / 64.12 |  |
| 24 | infinity | 0.93413 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 12.6108 | 1.8522E-04 | -2.2686E-06 | 0 | 0 |
| 9 | -100 | 7.7752E-04 | 2.5918E-05 | -2.1367E-06 | 9.212E-08 |
| 11 | -0.2317 | -9.4599E-05 | 6.2574E-06 | 0 | 0 |
| 15 | -100 | 1.0361E-03 | 6.2656E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.2 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.9339 | mm | 0.006 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 15 | mm | 0.06 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.9339 | mm | 0.0075 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 35 | mm | 0.14 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.9339 | mm | 0.0175 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: positions,
  thicknesses.
