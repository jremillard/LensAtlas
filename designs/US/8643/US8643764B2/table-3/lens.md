# Zoom lens, 12 elements, 6.05 to 23.46 mm, f/1.85 to 2.59

- lens: US8643764B2/table-3
- source: US8643764B2
- example: Table 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.05 to 23.46
- f_number: 1.85 to 2.59
- half_field_deg: 39.05 to 10.94
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Image pickup apparatus using zoom lens". It
has 12 elements and 6 aspheric surfaces. The focal length is 6.05 to 23.46 mm at f/1.85 to 2.59,
with a half field of 39.05 to 10.94 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d9 | d20 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 6.05 | 1.85 | 39.05 | 0.48 | 19.49 | 5.18 | 5.44 |
| 2 | 12.72 | 2.18 | 19.825 | 7.72 | 6.24 | 8.84 | 7.37 |
| 3 | 23.46 | 2.59 | 10.935 | 14.78 | 1.19 | 16.06 | 7.17 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.234 | 1 | 1.94595 / 17.98 | element 1 |
| 2 | 26.431 | 3.4 | 1.816 / 46.62 | element 2 |
| 3 | 304.697 | d3 | air |  |
| 4 | 58.742 | 1 | 1.883 / 40.76 | element 3 |
| 5 | 8.027 | 4.28 | air |  |
| 6 | -37.316 | 1 | 1.6935 / 53.21 | element 4, asphere |
| 7 | 27.854 | 1.53 | air | asphere |
| 8 | 25.275 | 1.91 | 1.92286 / 20.88 | element 5 |
| 9 | -1287.866 | d9 | air |  |
| 10 | infinity | 0.5 | air | stop |
| 11 | 14.062 | 2.11 | 1.85135 / 40.1 | element 6, asphere |
| 12 | -229.434 | 0.17 | air | asphere |
| 13 | 8.396 | 2.43 | 1.58913 / 61.14 | element 7 |
| 14 | 25.547 | 0.7 | 1.74077 / 27.79 | element 8 |
| 15 | 6.543 | 1.66 | air |  |
| 16 | -45.415 | 0.7 | 1.76182 / 26.52 | element 9 |
| 17 | 13.788 | 2.5 | 1.58313 / 59.38 | element 10 |
| 18 | -12.682 | 0.5 | air | asphere |
| 19 | infinity | 0.1 | 1.51 / 57 |  |
| 20 | infinity | d20 | air |  |
| 21 | 14.086 | 3 | 1.7432 / 49.34 | element 11, asphere |
| 22 | -61.445 | 0.8 | 1.69895 / 30.13 | element 12 |
| 23 | 50.317 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.22305E-04 | -3.78786E-06 | 1.6367E-08 | -3.83663E-10 |
| 7 | 0 | 4.70833E-05 | -3.49825E-06 | -1.99464E-08 | 2.89545E-10 |
| 11 | -0.862 | 5.16574E-05 | 1.85386E-07 | 0 | 0 |
| 12 | 0 | 9.42257E-05 | 0 | 0 | 0 |
| 18 | 0 | 1.6225E-05 | 1.1523E-07 | 0 | 0 |
| 21 | 0 | -5.48767E-06 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.05 | mm | 0.0242 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 12.72 | mm | 0.0509 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 23.46 | mm | 0.0938 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
