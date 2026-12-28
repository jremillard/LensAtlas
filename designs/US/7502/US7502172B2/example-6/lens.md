# Zoom lens, 7 elements, 6.5 to 18.6 mm, f/3.3 to 6

- lens: US7502172B2/example-6
- source: US7502172B2
- example: Example 6, TABLE-US-00016 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.5 to 18.6
- f_number: 3.3 to 6
- half_field_deg: 31.7 to 11.32
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom optical system and image taking apparatus
using the same". It has 7 elements and 7 aspheric surfaces. The focal length is 6.5 to 18.6 mm at
f/3.3 to 6, with a half field of 31.7 to 11.32 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d9 | d11 |
|---|---|---|---|---|---|---|
| 1 | 6.5 | 3.3 | 31.695 | 13.07 | 2.82 | 2.41 |
| 2 | 10.7 | 4.3 | 19.07 | 6.93 | 6.77 | 1.93 |
| 3 | 18.6 | 6 | 11.325 | 1.9 | 12.24 | 2.95 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -10.66 | 0.9 | 1.497 / 81.54 | element 1, asphere |
| 2 | 38.12 | d2 | air | asphere |
| 3 | 5.12 | 1.38 | 1.8061 / 40.92 | element 2, asphere |
| 4 | -30.3 | 0.1 | air | asphere |
| 5 | infinity | 0.31 | air | stop |
| 6 | 9.69 | 1.31 | 1.8061 / 40.92 | element 3 |
| 7 | -11.15 | 0.01 | 1.56384 / 60.67 | element 4 |
| 8 | -11.15 | 0.6 | 1.80518 / 25.42 | element 5 |
| 9 | 3.09 | d9 | air |  |
| 10 | 220.69 | 2.26 | 1.52542 / 55.78 | element 6, asphere |
| 11 | -8.44 | d11 | air | asphere |
| 12 | -264.24 | 0.9 | 1.52542 / 55.78 | element 7 |
| 13 | -20.73 | 0.13 | air | asphere |
| 14 | infinity | 0.4 | 1.54771 / 62.84 |  |
| 15 | infinity | 0.2 | air |  |
| 16 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 17 | infinity | 0.36 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 2.0954 | 9.9284E-04 | 1.4292E-05 | -9.7552E-07 | 2.0293E-08 |
| 2 | -100.2558 | 6.8011E-04 | 2.7395E-05 | -1.799E-06 | 2.102E-08 |
| 3 | -3.825 | 2.8008E-03 | -1.3642E-04 | 1.8252E-06 | 0 |
| 4 | -324.9321 | -1.1098E-03 | 2.5674E-04 | -3.4578E-05 | 0 |
| 10 | 178.1632 | 5.1733E-04 | 0 | 0 | 0 |
| 11 | -4.8466 | 1.1801E-04 | -3.9709E-05 | 1.742E-06 | -2.2736E-08 |
| 13 | -14.3108 | -6.3158E-04 | 1.5915E-04 | -3.9176E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.5 | mm | 0.051 | printed | TABLE-US-00016 or the text next to it |
| f_2 | focal length | position 2 | 10.7 | mm | 0.051 | printed | TABLE-US-00016 or the text next to it |
| f_3 | focal length | position 3 | 18.6 | mm | 0.0744 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
