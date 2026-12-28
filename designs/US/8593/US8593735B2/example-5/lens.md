# Zoom lens, 10 elements, 4.33 to 50.23 mm, f/3.16 to 6.56

- lens: US8593735B2/example-5
- source: US8593735B2
- example: Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.33 to 50.23
- f_number: 3.16 to 6.56
- half_field_deg: 45.58 to 4.27
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image forming optical system and electronic
image pickup apparatus using the same". It has 10 elements and 3 aspheric surfaces. The focal length
is 4.33 to 50.23 mm at f/3.16 to 6.56, with a half field of 45.58 to 4.27 degrees. The table gives 3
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

| position | focal length | F-number | half field (deg) | d5 | d11 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 4.33 | 3.16 | 45.58 | 0.25 | 11.81 | 3.45 | 2.96 |
| 2 | 13.25 | 5.42 | 15.845 | 6.84 | 5.23 | 12.13 | 2 |
| 3 | 50.23 | 6.56 | 4.27 | 20.73 | 0.5 | 16.22 | 2.5 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.153 | 0.6 | 1.84666 / 23.78 | element 1 |
| 2 | 15.747 | 2.07 | 1.6968 / 55.53 | element 2 |
| 3 | 55.881 | 0.1 | air |  |
| 4 | 30.86 | 1.22 | 1.83481 / 42.71 | element 3 |
| 5 | 70.088 | d5 | air |  |
| 6 | 65.046 | 0.3 | 1.883 / 40.76 | element 4 |
| 7 | 5.06 | 2.57 | air |  |
| 8 | -17.94 | 0.3 | 1.883 / 40.76 | element 5 |
| 9 | 19.069 | 0.1 | air |  |
| 10 | 10.573 | 1.43 | 1.92286 / 18.9 | element 6 |
| 11 | -305.006 | d11 | air |  |
| 12 | infinity | 0 | air | stop |
| 13 | 4.152 | 1.72 | 1.58313 / 59.38 | element 7, conic |
| 14 | -17.805 | 0.1 | air | asphere |
| 15 | 8.529 | 1.15 | 1.84666 / 23.78 | element 8 |
| 16 | 20 | 1.08 | 2.00178 / 19.32 | element 9 |
| 17 | 3.959 | d17 | air | asphere |
| 18 | -139.8 | 1.8 | 1.52542 / 55.78 | element 10 |
| 19 | -8.126 | d19 | air | asphere |
| 20 | infinity | 0.3 | 1.54771 / 62.84 |  |
| 21 | infinity | 0.5 | air |  |
| 22 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 23 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | -0.518 | 0 | 0 | 0 |
| 14 | 0 | 4.89028E-04 | 0 | 0 |
| 17 | 0 | 2.59392E-03 | 2.31576E-04 | 5.71554E-05 |
| 19 | 0 | 5.24849E-04 | -4.4563E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.33 | mm | 0.0173 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 13.25 | mm | 0.053 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 50.23 | mm | 0.201 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
