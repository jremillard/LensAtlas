# Zoom lens, 9 elements, 4.33 to 51.96 mm, f/3.24 to 6.62

- lens: US8593735B2/example-1
- source: US8593735B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.33 to 51.96
- f_number: 3.24 to 6.62
- half_field_deg: 45.1 to 4.13
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image forming optical system and electronic
image pickup apparatus using the same". It has 9 elements and 4 aspheric surfaces. The focal length
is 4.33 to 51.96 mm at f/3.24 to 6.62, with a half field of 45.1 to 4.13 degrees. The table gives 3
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

| position | focal length | F-number | half field (deg) | d5 | d11 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 4.33 | 3.24 | 45.1 | 0.25 | 10.04 | 2.96 | 3.4 |
| 2 | 13.25 | 5.58 | 15.81 | 6.78 | 5.03 | 12.26 | 2.12 |
| 3 | 51.96 | 6.62 | 4.135 | 18.94 | 0.7 | 15.98 | 2.5 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.321 | 0.7 | 1.84666 / 23.78 | element 1 |
| 2 | 15.861 | 2.25 | 1.72916 / 54.68 | element 2 |
| 3 | 75.647 | 0.1 | air |  |
| 4 | 28.092 | 1.29 | 1.816 / 46.62 | element 3 |
| 5 | 64.546 | d5 | air |  |
| 6 | 60.757 | 0.3 | 1.883 / 40.76 | element 4 |
| 7 | 4.613 | 2.3 | air |  |
| 8 | -15.657 | 0.3 | 1.816 / 46.62 | element 5 |
| 9 | 19.31 | 0.1 | air |  |
| 10 | 9.524 | 1.22 | 1.94595 / 17.98 | element 6 |
| 11 | 63.058 | d11 | air |  |
| 12 | infinity | 0.3 | air | stop |
| 13 | 4.259 | 2.04 | 1.58313 / 59.38 | element 7, asphere |
| 14 | -16.341 | 0.1 | air | asphere |
| 15 | 10.379 | 2.4 | 2.10223 / 16.77 | element 8 |
| 16 | 4.561 | d16 | air | asphere |
| 17 | -837.462 | 1.8 | 1.52542 / 55.78 | element 9 |
| 18 | -8.355 | d18 | air | asphere |
| 19 | infinity | 0.3 | 1.54771 / 62.84 |  |
| 20 | infinity | 0.5 | air |  |
| 21 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | -0.862 | 3.8352E-04 | 0 | 0 |
| 14 | 0 | 1.3633E-04 | 0 | 0 |
| 16 | 0 | 2.70393E-03 | 2.83818E-04 | 1.94964E-05 |
| 18 | 0 | 4.39028E-04 | -3.27677E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.33 | mm | 0.0173 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 13.25 | mm | 0.053 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 51.96 | mm | 0.208 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
