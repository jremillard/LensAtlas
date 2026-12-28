# Zoom lens, 13 elements, 14.38 to 41.23 mm, f/3.37 to 6.41

- lens: US8320052B2/example-6
- source: US8320052B2
- example: Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.38 to 41.23
- f_number: 3.37 to 6.41
- half_field_deg: 39.17 to 15.12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image forming optical system and image pick up
apparatus using the same". It has 13 elements and 5 aspheric surfaces. The focal length is 14.38 to
41.23 mm at f/3.37 to 6.41, with a half field of 39.17 to 15.12 degrees. The table gives 3
positions.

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
| 1 | 14.38 | 3.37 | 39.175 | 31.09 | 2.12 | 3.5 |
| 2 | 24.25 | 4.7 | 25.33 | 15.73 | 1.72 | 19.36 |
| 3 | 41.23 | 6.41 | 15.125 | 1 | 15.4 | 20.4 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 297.95 | 1.85 | 1.7725 / 45 | element 1 |
| 2 | 19.92 | 3.29 | air |  |
| 3 | 45.013 | 2 | 1.58313 / 59.38 | element 2 |
| 4 | 16.01 | 8.29 | air | asphere |
| 5 | 32.171 | 2.5 | 1.84666 / 23.78 | element 3 |
| 6 | 79.661 | d6 | air |  |
| 7 | 36.332 | 2.31 | 1.883 / 40.76 | element 4 |
| 8 | -96.327 | 2.19 | air |  |
| 9 | 13.839 | 4 | 1.497 / 81.54 | element 5, asphere |
| 10 | -66.262 | 1 | 1.91082 / 35.25 | element 6 |
| 11 | 25.898 | 1.43 | air |  |
| 12 | infinity | 2.67 | air | stop |
| 13 | -113.139 | 1 | 1.5927 / 35.31 | element 7 |
| 14 | 12.543 | 0.49 | air |  |
| 15 | 10.536 | 3 | 1.51633 / 64.14 | element 8 |
| 16 | 20 | 1 | 1.53172 / 48.84 | element 9 |
| 17 | 15.249 | 0.67 | air |  |
| 18 | 13.789 | 6.16 | 1.497 / 81.61 | element 10, asphere |
| 19 | -74.236 | d19 | air | asphere |
| 20 | 91.35 | 1 | 1.801 / 34.97 | element 11 |
| 21 | 18.744 | 1 | 1.63387 / 23.38 | element 12 |
| 22 | 38.251 | d22 | air | asphere |
| 23 | -215.57 | 3.5 | 1.757 / 47.82 | element 13 |
| 24 | -32.474 | 10 | air |  |
| 25 | infinity | 4.8 | 1.51633 / 64.14 |  |
| 26 | infinity | 1.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | -0.538 | -1.18539E-05 | -2.04484E-07 | 2.0549E-09 | -1.12439E-11 | 2.2442E-14 |
| 9 | -0.21 | 3.00565E-05 | -8.44416E-08 | 9.19833E-09 | -8.10982E-11 | 0 |
| 18 | -2.6 | 2.65903E-06 | 5.41781E-07 | -7.0359E-08 | 6.75942E-10 | 0 |
| 19 | 9.138 | 5.79735E-05 | 1.07032E-06 | -4.36785E-08 | 4.75773E-10 | 0 |
| 22 | 0 | 1.024E-05 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.38 | mm | 0.0575 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 24.25 | mm | 0.097 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 41.23 | mm | 0.165 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
