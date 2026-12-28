# Zoom lens, 22 elements, 153 to 391.99 mm, f/4.58

- lens: US10955644B2/example-36
- source: US10955644B2
- example: Example 36, TABLE-US-00038 in text.md
- type: zoom lens
- elements: 22
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 153 to 391.99
- f_number: 4.58
- half_field_deg: 4.04 to 1.57
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom optical system, image pickup optical
system, and image pickup apparatus using the same". It has 22 elements and 2 aspheric surfaces. The
focal length is 153 to 391.99 mm at f/4.58, with a half field of 4.04 to 1.57 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d10 | d19 | d21 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 153 | 4.58 | 4.035 | 20.45 | 52.56 | 4.2 | 14 | 18.97 |
| 2 | 240 | 4.58 | 2.57 | 69.11 | 35.75 | 3.35 | 10.99 | 21.98 |
| 3 | 391.99 | 4.58 | 1.57 | 100.81 | 1.5 | 9.9 | 5.5 | 27.47 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 181.862 | 8.85 | 1.48749 / 70.23 | element 1 |
| 2 | -865.008 | 0.4 | air |  |
| 3 | 137.609 | 3.2 | 1.72047 / 34.71 | element 2 |
| 4 | 85.184 | 11.16 | 1.43875 / 94.66 | element 3 |
| 5 | 390.122 | d5 | air |  |
| 6 | 259.552 | 2.21 | 1.48749 / 70.23 | element 4 |
| 7 | 42.628 | 7.5 | 1.84666 / 23.78 | element 5 |
| 8 | 55.583 | 7.9 | air |  |
| 9 | -101.856 | 1.8 | 1.72916 / 54.68 | element 6 |
| 10 | 337.77 | d10 | air |  |
| 11 | 59.262 | 7.05 | 1.744 / 44.78 | element 7 |
| 12 | -1026.946 | 2.53 | air |  |
| 13 | 38.888 | 9.59 | 1.497 / 81.54 | element 8 |
| 14 | -147.546 | 4.37 | 1.734 / 51.47 | element 9 |
| 15 | 33.23 | 2.29 | air |  |
| 16 | 53.872 | 2 | 1.85478 / 24.8 | element 10 |
| 17 | 32.955 | 6.12 | 1.497 / 81.54 | element 11 |
| 18 | 144.445 | 3.5 | air |  |
| 19 | infinity | d19 | air | stop |
| 20 | 37.882 | 9.34 | 1.497 / 81.54 | element 12, asphere |
| 21 | -129.114 | d21 | air | asphere |
| 22 | 383.816 | 1.72 | 1.72916 / 54.68 | element 13 |
| 23 | 26.565 | 2.01 | 1.72 / 46.02 | element 14 |
| 24 | 32.352 | d24 | air |  |
| 25 | 80.605 | 1.2 | 1.8061 / 33.27 | element 15 |
| 26 | 33.27 | 2.83 | air |  |
| 27 | 32.833 | 4.2 | 1.51633 / 64.14 | element 16 |
| 28 | -71.758 | 3 | air |  |
| 29 | -360.577 | 2.8 | 1.85478 / 24.8 | element 17 |
| 30 | -48.02 | 1 | 1.59282 / 68.63 | element 18 |
| 31 | 28.674 | 5.34 | air |  |
| 32 | -84.373 | 1 | 1.7725 / 49.6 | element 19 |
| 33 | 46.556 | 3 | air |  |
| 34 | 58.135 | 3.7 | 1.673 / 38.15 | element 20 |
| 35 | -404.506 | 4.52 | air |  |
| 36 | 46.593 | 6 | 1.738 / 32.26 | element 21 |
| 37 | -29.142 | 1.5 | 1.8081 / 22.76 | element 22 |
| 38 | -105.732 | 26.75 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 20 | 0 | -1.75027E-06 | 7.83521E-10 | 3.81938E-12 |
| 21 | 0 | 9.1602E-07 | 1.5653E-09 | 1.31372E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 153 | mm | 0.612 | printed | TABLE-US-00038 or the text next to it |
| f_2 | focal length | position 2 | 240 | mm | 0.96 | printed | TABLE-US-00038 or the text next to it |
| f_3 | focal length | position 3 | 391.99 | mm | 1.57 | printed | TABLE-US-00038 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
