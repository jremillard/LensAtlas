# Zoom lens, 10 elements, 5.05 to 19.49 mm, f/1.85 to 2.82

- lens: US8928993B2/example-3
- source: US8928993B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.05 to 19.49
- f_number: 1.85 to 2.82
- half_field_deg: 38.78 to 10.99
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus using the
same". It has 10 elements and 4 aspheric surfaces. The focal length is 5.05 to 19.49 mm at f/1.85 to
2.82, with a half field of 38.78 to 10.99 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d8 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 5.05 | 1.85 | 38.78 | 0.3 | 19.58 | 3.33 | 3.82 |
| 2 | 9.5 | 2.22 | 22.575 | 4.91 | 7.86 | 5.35 | 5.31 |
| 3 | 19.49 | 2.82 | 10.995 | 14.26 | 1.15 | 9.82 | 6.97 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.61 | 1.98 | 1.437 / 95.1 | element 1 |
| 2 | -62.539 | d2 | air |  |
| 3 | -177.607 | 0.4 | 1.883 / 40.76 | element 2 |
| 4 | 8.662 | 3.16 | air |  |
| 5 | -30.819 | 0.4 | 1.72916 / 54.68 | element 3 |
| 6 | 106.371 | 0.19 | air |  |
| 7 | 18.181 | 1.57 | 1.92286 / 18.9 | element 4 |
| 8 | 107.134 | d8 | air |  |
| 9 | infinity | 0.1 | air | stop |
| 10 | 8.164 | 1.8 | 1.7432 / 49.29 | element 5, asphere |
| 11 | 2266.058 | 0.1 | air | asphere |
| 12 | 7.396 | 1.74 | 1.883 / 40.76 | element 6 |
| 13 | 52.632 | 0.4 | 1.84666 / 23.78 | element 7 |
| 14 | 4.647 | 1.7 | air |  |
| 15 | -19.473 | 0.4 | 1.60342 / 38.03 | element 8 |
| 16 | 20.125 | 1.15 | 1.7432 / 49.29 | element 9 |
| 17 | -17.07 | d17 | air | asphere |
| 18 | 10.632 | 1.38 | 1.52542 / 55.78 | element 10, asphere |
| 19 | 38.861 | d19 | air |  |
| 20 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.5 | air |  |
| 22 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 23 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | -1.376E-04 | -2.97778E-06 | -3.44388E-08 |
| 11 | 0 | 7.33111E-05 | -2.67414E-06 | 0 |
| 17 | 0 | 8.08396E-05 | 8.15239E-07 | 0 |
| 18 | 0 | -9.67408E-05 | -7.54455E-07 | 2.45503E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.05 | mm | 0.0202 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 9.5 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 19.49 | mm | 0.078 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
