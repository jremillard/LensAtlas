# Zoom lens, 16 elements, 12.274 to 98.502 mm, f/4.04 to 4.06

- lens: US10690895B2/example-13
- source: US10690895B2
- example: Example 13, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.274 to 98.502
- f_number: 4.04 to 4.06
- half_field_deg: 41.15 to 6.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 16 elements and 4 aspheric surfaces. The focal length is 12.274 to 98.502 mm at f/4.04
to 4.06, with a half field of 41.15 to 6.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d14 | d22 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 12.274 | 4.04 | 41.15 | 0.667 | 39.423 | 24.907 | 1.946 | 4.275 |
| 2 | 34.612 | 4.046 | 17.2 | 20.688 | 19.402 | 8.784 | 6.28 | 16.064 |
| 3 | 98.502 | 4.056 | 6.05 | 38.892 | 1.198 | 0.916 | 18.564 | 11.648 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 84.112 | 2 | 1.85478 / 24.8 | element 1 |
| 2 | 63.072 | 5.787 | 1.497 / 81.61 | element 2 |
| 3 | 541.14 | 0.15 | air |  |
| 4 | 54.16 | 4.372 | 1.497 / 81.61 | element 3 |
| 5 | 207.88 | d5 | air |  |
| 6 | 163.461 | 1.8 | 1.883 / 40.76 | element 4 |
| 7 | 16.593 | 9.402 | air |  |
| 8 | -21.474 | 1.2 | 1.497 / 81.61 | element 5, asphere |
| 9 | 137.235 | 0.2 | air | asphere |
| 10 | 332001.25 | 5.331 | 1.85478 / 24.8 | element 6 |
| 11 | -27.704 | 2.869 | air |  |
| 12 | -18.646 | 1.2 | 1.8061 / 40.92 | element 7 |
| 13 | -28.723 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 22.214 | 6.638 | 1.58313 / 59.38 | element 8, asphere |
| 16 | -66.357 | 0.169 | air | asphere |
| 17 | 57.82 | 4.99 | 1.54814 / 45.79 | element 9 |
| 18 | -47.153 | 1 | 1.83481 / 42.73 | element 10 |
| 19 | -50.946 | 0.217 | air |  |
| 20 | 749.388 | 1 | 1.90366 / 31.32 | element 11 |
| 21 | 15.82 | 8.703 | 1.497 / 81.61 | element 12 |
| 22 | -32.469 | d22 | air |  |
| 23 | 361.077 | 1 | 1.883 / 40.8 | element 13 |
| 24 | 12.943 | 3.228 | 1.89286 / 20.36 | element 14 |
| 25 | 18.839 | d25 | air |  |
| 26 | 60.646 | 1 | 1.83481 / 42.73 | element 15 |
| 27 | 31.523 | 0.3 | air |  |
| 28 | 27.131 | 6.124 | 1.497 / 81.61 | element 16 |
| 29 | -34.293 | 20.65 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0.6333 | 1.8614E-05 | -1.2451E-08 | 3.9104E-10 |
| 9 | 3.9864 | -2.0845E-05 | -1.9826E-08 | 1.0492E-11 |
| 15 | 0 | -1.1463E-05 | -3.0389E-09 | 3.3649E-11 |
| 16 | 0 | 2.278E-05 | -1.3444E-08 | 8.02E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.274 | mm | 0.0491 | printed | TABLE-US-00013 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 20.65 | mm | 0.0826 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 34.612 | mm | 0.138 | printed | TABLE-US-00013 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 20.65 | mm | 0.0826 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 98.502 | mm | 0.394 | printed | TABLE-US-00013 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 20.65 | mm | 0.0826 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
