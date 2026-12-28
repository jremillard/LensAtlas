# Zoom lens, 10 elements, 4.59 to 17.7 mm, f/1.85 to 2.75

- lens: US9285570B2/example-7
- source: US9285570B2
- example: Example 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.59 to 17.7
- f_number: 1.85 to 2.75
- half_field_deg: 40.66 to 12.12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 10 elements and 4 aspheric surfaces. The focal length is 4.59 to 17.7 mm at f/1.85 to
2.75, with a half field of 40.66 to 12.12 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d9 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 4.59 | 1.85 | 40.655 | 0.3 | 15.39 | 2.6 | 4.24 |
| 2 | 8.8 | 2.21 | 23.985 | 4.41 | 6.21 | 3.77 | 6.11 |
| 3 | 17.7 | 2.75 | 12.125 | 11.27 | 1.01 | 5.89 | 8.14 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.801 | 0.65 | 1.94595 / 17.98 | element 1 |
| 2 | 19.462 | 2.33 | 1.91082 / 35.25 | element 2 |
| 3 | 221.469 | d3 | air |  |
| 4 | 66.846 | 0.4 | 1.91082 / 35.25 | element 3 |
| 5 | 6.458 | 3.43 | air |  |
| 6 | -24.711 | 0.4 | 1.91082 / 35.25 | element 4 |
| 7 | 25.114 | 0.28 | air |  |
| 8 | 15.744 | 1.74 | 1.94595 / 17.98 | element 5 |
| 9 | -82.384 | d9 | air |  |
| 10 | infinity | 0.1 | air | stop |
| 11 | 6.485 | 2.11 | 1.7432 / 49.29 | element 6, asphere |
| 12 | -27.523 | 0.4 | air | asphere |
| 13 | 12.878 | 1.17 | 1.83481 / 42.71 | element 7 |
| 14 | -76.395 | 0.4 | 1.84666 / 23.78 | element 8 |
| 15 | 4.92 | 1.32 | air |  |
| 16 | -14.943 | 0.97 | 1.497 / 81.54 | element 9 |
| 17 | -7.709 | d17 | air | asphere |
| 18 | 10.579 | 1.18 | 1.52542 / 55.78 | element 10, asphere |
| 19 | 31.493 | d19 | air |  |
| 20 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.4 | air |  |
| 22 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 23 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 0 | -2.984E-04 | -4.77058E-06 | 0 |
| 12 | 0 | 5.68408E-04 | -1.01359E-05 | 2.33434E-07 |
| 17 | 0 | -3.00895E-04 | 6.51196E-06 | 0 |
| 18 | 0 | -1.48167E-04 | 2.74589E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.59 | mm | 0.0184 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 8.8 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 17.7 | mm | 0.0708 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
