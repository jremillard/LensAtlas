# Zoom lens, 11 elements, 5.06 to 24.29 mm, f/1.66 to 2.75

- lens: US9285570B2/example-9
- source: US9285570B2
- example: Example 9, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.06 to 24.29
- f_number: 1.66 to 2.75
- half_field_deg: 38.19 to 8.88
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 11 elements and 4 aspheric surfaces. The focal length is 5.06 to 24.29 mm at f/1.66 to
2.75, with a half field of 38.19 to 8.88 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d9 | d18 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 5.06 | 1.66 | 38.185 | 0.3 | 21.19 | 3.73 | 3.85 |
| 2 | 11.08 | 2.11 | 19.385 | 6.8 | 7.72 | 5.16 | 6.78 |
| 3 | 24.29 | 2.75 | 8.885 | 15.76 | 1.67 | 10.47 | 8.25 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.075 | 0.6 | 1.84666 / 23.78 | element 1 |
| 2 | 23 | 2.84 | 1.72916 / 54.68 | element 2 |
| 3 | -1300.138 | d3 | air |  |
| 4 | 233.228 | 0.7 | 1.883 / 40.76 | element 3 |
| 5 | 8.384 | 4.83 | air |  |
| 6 | -23.708 | 0.6 | 1.883 / 40.76 | element 4 |
| 7 | 50.71 | 0.2 | air |  |
| 8 | 23.688 | 1.57 | 1.92286 / 18.9 | element 5 |
| 9 | -95.265 | d9 | air |  |
| 10 | infinity | 0.1 | air | stop |
| 11 | 9.233 | 2.07 | 1.8061 / 40.92 | element 6, asphere |
| 12 | 7180.221 | 0.6 | air | asphere |
| 13 | 8.833 | 1.66 | 1.883 / 40.76 | element 7 |
| 14 | 67.747 | 0.4 | 1.8081 / 22.76 | element 8 |
| 15 | 5.247 | 2.2 | air |  |
| 16 | 93.595 | 0.4 | 1.6398 / 34.46 | element 9 |
| 17 | 9.237 | 1.37 | 1.58313 / 59.38 | element 10 |
| 18 | -52.709 | d18 | air | asphere |
| 19 | 10.837 | 1.9 | 1.52542 / 55.78 | element 11, asphere |
| 20 | 70 | d20 | air |  |
| 21 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.5 | air |  |
| 23 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 24 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 0 | -1.31857E-04 | -2.6464E-08 | -3.53586E-08 |
| 12 | 0 | 2.94426E-05 | 3.87098E-07 | -2.11287E-08 |
| 18 | 0 | -4.19872E-05 | 3.8697E-06 | -2.50064E-07 |
| 19 | 0 | -1.00184E-04 | 5.05708E-07 | -4.91562E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.06 | mm | 0.0202 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 11.08 | mm | 0.0443 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 24.29 | mm | 0.0972 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
