# Zoom lens, 11 elements, 6.05 to 23.46 mm, f/1.83 to 3.54

- lens: US8643764B2/table-5
- source: US8643764B2
- example: Table 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.05 to 23.46
- f_number: 1.83 to 3.54
- half_field_deg: 39.39 to 11.04
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Image pickup apparatus using zoom lens". It
has 11 elements and 5 aspheric surfaces. The focal length is 6.05 to 23.46 mm at f/1.83 to 3.54,
with a half field of 39.39 to 11.04 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d17 | d20 |
|---|---|---|---|---|---|---|
| 1 | 6.05 | 1.83 | 39.39 | 30.23 | 4.01 | 3.7 |
| 2 | 11.89 | 2.31 | 21.515 | 9.28 | 9.76 | 5.84 |
| 3 | 23.46 | 3.54 | 11.035 | 1.73 | 30.27 | 3.53 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.291 | 1.3 | 1.6935 / 53.21 | element 1 |
| 2 | 11.457 | 4.65 | air | asphere |
| 3 | -91.23 | 1.2 | 1.883 / 40.76 | element 2 |
| 4 | 16.522 | 2.89 | air |  |
| 5 | 23.937 | 2.5 | 2.00069 / 25.46 | element 3 |
| 6 | 156.171 | d6 | air |  |
| 7 | infinity | 0.34 | air | stop |
| 8 | 14.471 | 2.02 | 1.7432 / 49.34 | element 4, asphere |
| 9 | 113.908 | 0.1 | air | asphere |
| 10 | 8.37 | 2.6 | 1.7725 / 49.6 | element 5 |
| 11 | 16.442 | 0.8 | 1.7847 / 26.29 | element 6 |
| 12 | 6.111 | 1.98 | air |  |
| 13 | -140.383 | 0.7 | 1.60342 / 38.03 | element 7 |
| 14 | 14.17 | 2.39 | 1.51633 / 64.14 | element 8 |
| 15 | -17.56 | 0.5 | air | asphere |
| 16 | infinity | 0.1 | 1.59 / 30 |  |
| 17 | infinity | d17 | air |  |
| 18 | 26.031 | 2.9 | 1.72916 / 54.68 | element 9 |
| 19 | -19.182 | 0.7 | 1.7552 / 27.51 | element 10 |
| 20 | -109.567 | d20 | air |  |
| 21 | 30.351 | 1.5 | 1.58313 / 59.38 | element 11, asphere |
| 22 | 39.738 | 2.94 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.146 | 4.02045E-05 | 2.51202E-07 | -1.6604E-09 | -9.07767E-13 |
| 8 | -0.729 | 2.3208E-05 | 3.54887E-07 | 0 | 0 |
| 9 | 0 | 4.51977E-05 | 3.40776E-07 | 0 | 0 |
| 15 | 0 | 2.11001E-05 | -1.23026E-06 | 0 | 0 |
| 21 | 0 | -1.27345E-04 | 1.79933E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.05 | mm | 0.0242 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 11.89 | mm | 0.0476 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 23.46 | mm | 0.0938 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
