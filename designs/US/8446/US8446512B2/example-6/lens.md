# Zoom lens, 6 elements, 14.4 to 41.47 mm, f/4.12 to 6.84

- lens: US8446512B2/example-6
- source: US8446512B2
- example: Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.4 to 41.47
- f_number: 4.12 to 6.84
- half_field_deg: 41.7 to 14.77
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image forming optical system and electronic
image pickup apparatus equipped with same". It has 6 elements and 4 aspheric surfaces. The focal
length is 14.4 to 41.47 mm at f/4.12 to 6.84, with a half field of 41.7 to 14.77 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 |
|---|---|---|---|---|---|---|
| 1 | 14.4 | 4.12 | 41.695 | 31.14 | 3.05 | 6.41 |
| 2 | 30.24 | 5.81 | 20.31 | 9.64 | 8.7 | 13.65 |
| 3 | 41.47 | 6.84 | 14.77 | 3.4 | 13.8 | 14.45 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -75.501 | 0.8 | 1.72903 / 54.04 | element 1, asphere |
| 2 | 15.336 | 2.48 | air |  |
| 3 | 19.653 | 3.02 | 1.84666 / 23.78 | element 2 |
| 4 | 38 | d4 | air |  |
| 5 | infinity | 1 | air | stop |
| 6 | 7.951 | 3.4 | 1.59201 / 67.02 | element 3, asphere |
| 7 | -68.007 | 0.1 | air |  |
| 8 | 14.373 | 1.25 | 1.84666 / 23.78 | element 4 |
| 9 | 8.17 | d9 | air | asphere |
| 10 | 153.275 | 0.8 | 1.52542 / 55.78 | element 5 |
| 11 | 15.327 | d11 | air | asphere |
| 12 | -134.602 | 3.79 | 1.72916 / 54.68 | element 6 |
| 13 | -21.712 | 14.09 | air |  |
| 14 | infinity | 2.66 | 1.51633 / 64.14 |  |
| 15 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.76592E-05 | -6.27372E-09 | 0 | 0 |
| 6 | -0.897 | 1.96475E-04 | 9.79131E-07 | -8.27903E-09 | 0 |
| 9 | 0 | 3.31794E-04 | 9.99366E-06 | -1.7886E-07 | 1.69952E-08 |
| 11 | 0 | 4.95674E-05 | -1.81708E-06 | 1.93822E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.4 | mm | 0.0576 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 30.24 | mm | 0.121 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 41.47 | mm | 0.166 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
