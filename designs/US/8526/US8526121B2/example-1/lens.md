# Zoom lens, 14 elements, 3.52 to 34.66 mm, f/1.85 to 2.88

- lens: US8526121B2/example-1
- source: US8526121B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.52 to 34.66
- f_number: 1.85 to 2.88
- half_field_deg: 38.18 to 4.93
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus equipped
with zoom lens". It has 14 elements and 2 aspheric surfaces. The focal length is 3.52 to 34.66 mm at
f/1.85 to 2.88, with a half field of 38.18 to 4.93 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d9 | d17 | d18 | d24 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.52 | 1.85 | 38.18 | 0.59 | 26.53 | 8.09 | 2 | 5.91 |
| 2 | 15.88 | 2.61 | 10.68 | 18.44 | 8.68 | 2.25 | 3.82 | 9.93 |
| 3 | 34.66 | 2.88 | 4.93 | 24.8 | 2.32 | 2.03 | 4.5 | 9.46 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -380.702 | 1.35 | 1.90366 / 31.3 | element 1 |
| 2 | 38.575 | 3.15 | air |  |
| 3 | 115.168 | 3.13 | 1.72916 / 54.7 | element 2 |
| 4 | -188.992 | 0.18 | air |  |
| 5 | 78.282 | 1.35 | 1.72825 / 28.5 | element 3 |
| 6 | 31.108 | 5.13 | 1.83481 / 42.7 | element 4 |
| 7 | -601.451 | 0.18 | air |  |
| 8 | 30.855 | 4.04 | 1.72916 / 54.7 | element 5 |
| 9 | -1814.505 | d9 | air |  |
| 10 | 211.256 | 0.7 | 1.90366 / 31.3 | element 6 |
| 11 | 6.994 | 2.38 | air |  |
| 12 | -356.214 | 0.6 | 1.92286 / 18.9 | element 7 |
| 13 | 29.264 | 1.63 | air |  |
| 14 | -12.821 | 0.6 | 1.883 / 40.8 | element 8 |
| 15 | 3087.761 | 0.2 | air |  |
| 16 | 33.849 | 2.4 | 1.92286 / 18.9 | element 9 |
| 17 | -16.448 | d17 | air |  |
| 18 | infinity | d18 | air | stop |
| 19 | 10.785 | 2.82 | 1.58313 / 59.4 | element 10, asphere |
| 20 | -1000 | 6.35 | air |  |
| 21 | 31.263 | 0.6 | 1.84666 / 23.9 | element 11 |
| 22 | 9.92 | 0.6 | air |  |
| 23 | 19.406 | 2.05 | 1.58313 / 59.4 | element 12, asphere |
| 24 | -101.225 | d24 | air |  |
| 25 | 10.346 | 3.5 | 1.51633 / 64.1 | element 13 |
| 26 | -11.86 | 0.89 | 1.84666 / 23.9 | element 14 |
| 27 | -27.227 | d27 | air |  |
| 28 | infinity | 0.5 | 1.544 / 60 |  |
| 29 | infinity | 2.87 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 19 | -0.689675 | -7.92673E-06 | 1.10342E-07 | -1.26501E-09 |
| 23 | -1.03383 | -2.31662E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.52 | mm | 0.0141 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 15.88 | mm | 0.0635 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 34.66 | mm | 0.139 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
