# Zoom lens, 11 elements, 6.05 to 23.46 mm, f/1.82 to 2.43

- lens: US8643764B2/table-1
- source: US8643764B2
- example: Table 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.05 to 23.46
- f_number: 1.82 to 2.43
- half_field_deg: 39.25 to 10.99
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Image pickup apparatus using zoom lens". It
has 11 elements and 6 aspheric surfaces. The focal length is 6.05 to 23.46 mm at f/1.82 to 2.43,
with a half field of 39.25 to 10.99 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d9 | d20 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 6.05 | 1.82 | 39.25 | 0.3 | 21.11 | 2.36 | 7.37 |
| 2 | 12.7 | 2.14 | 20 | 7.62 | 6.5 | 5.53 | 9 |
| 3 | 23.46 | 2.43 | 10.99 | 16.02 | 1.1 | 11.09 | 8.3 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.407 | 1 | 1.94595 / 17.98 | element 1 |
| 2 | 24.711 | 3.71 | 1.816 / 46.62 | element 2 |
| 3 | 181.957 | d3 | air |  |
| 4 | 62.535 | 1 | 1.883 / 40.76 | element 3 |
| 5 | 8.539 | 4.99 | air |  |
| 6 | -35.795 | 0.8 | 1.58313 / 59.38 | element 4, asphere |
| 7 | 15.195 | 1.4 | air | asphere |
| 8 | 23.234 | 2.08 | 2.00069 / 25.46 | element 5 |
| 9 | -202.836 | d9 | air |  |
| 10 | infinity | 0.5 | air | stop |
| 11 | 11.02 | 2.44 | 1.58313 / 59.38 | element 6, asphere |
| 12 | -53.044 | 0.1 | air | asphere |
| 13 | 9.183 | 2.4 | 1.801 / 34.97 | element 7 |
| 14 | 17.413 | 0.7 | 1.80518 / 25.42 | element 8 |
| 15 | 6.265 | 1.8 | air |  |
| 16 | -40.899 | 0.7 | 1.69895 / 30.13 | element 9 |
| 17 | 12.775 | 2.64 | 1.497 / 81.61 | element 10 |
| 18 | -10.249 | 0.5 | air | asphere |
| 19 | infinity | 0.1 | 1.59 / 30 |  |
| 20 | infinity | d20 | air |  |
| 21 | 12.126 | 2.49 | 1.497 / 81.54 | element 11, asphere |
| 22 | 63.255 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 8.82324E-05 | -3.16588E-06 | 3.95523E-08 | -3.06841E-10 |
| 7 | 0 | -2.34654E-05 | -3.4052E-06 | 3.18367E-08 | -1.86747E-10 |
| 11 | 0 | -5.09661E-05 | -4.13815E-08 | -5.03716E-09 | 0 |
| 12 | 0 | 1.14214E-04 | 8.07123E-08 | 0 | 0 |
| 18 | 0 | -8.2648E-06 | 3.1459E-07 | -8.7372E-08 | 0 |
| 21 | 0 | -2.99323E-05 | 2.94977E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.05 | mm | 0.0242 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 12.7 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 23.46 | mm | 0.0938 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
