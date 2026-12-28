# Zoom lens, 7 elements, 5 to 14.334 mm, f/2.82 to 5.15

- lens: US8085477B2/example-6
- source: US8085477B2
- example: Numerical Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5 to 14.334
- f_number: 2.82 to 5.15
- half_field_deg: 32.6 to 10.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image forming optical system and electronic
image pickup apparatus using the same". It has 7 elements and 6 aspheric surfaces. The focal length
is 5 to 14.334 mm at f/2.82 to 5.15, with a half field of 32.6 to 10.7 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d11 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 4.99998 | 2.8179 | 32.6 | 8.59361 | 2.6 | 2.1 | 0.38121 |
| 2 | 8.78989 | 3.8485 | 17.4 | 3.79827 | 6.10474 | 1.7338 | 0.37995 |
| 3 | 14.33392 | 5.1499 | 10.7 | 0.8 | 10.32345 | 1.97877 | 0.37987 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -9.3178 | 0.51 | 1.48749 / 70.23 | element 1, asphere |
| 2 | 8.3 | 0.4693 | 1.63494 / 23.22 | element 2 |
| 3 | 14.2906 | d3 | air | asphere |
| 4 | infinity | -0.2 | air | stop |
| 5 | 4.1436 | 1.25 | 1.76802 / 49.24 | element 3, asphere |
| 6 | -33.5907 | 0.2 | air | asphere |
| 7 | 6.4435 | 0.9 | 1.883 / 40.76 | element 4 |
| 8 | 55.9101 | 0.4 | 1.84666 / 23.78 | element 5 |
| 9 | 2.9099 | d9 | air |  |
| 10 | -86.6892 | 1.7 | 1.8061 / 40.92 | element 6 |
| 11 | -6.839 | d11 | air | asphere |
| 12 | -10 | 0.5 | 1.52542 / 55.78 | element 7, asphere |
| 13 | -26 | 0.2 | air |  |
| 14 | infinity | 0.4 | 1.51633 / 64.14 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -1.0096 | 0 | 4.395E-05 | -9.9585E-07 |
| 3 | -1.8372 | -1.5697E-04 | 5.5163E-05 | 6.1396E-08 |
| 5 | -2.3593 | 3.7665E-03 | 1.8088E-04 | 6.46E-05 |
| 6 | -15.7369 | 2.2973E-03 | 3.5664E-04 | 8.2212E-05 |
| 11 | 0 | 5.9653E-04 | -1.1878E-05 | 0 |
| 12 | 0 | -1.7882E-03 | 3.1137E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.99998 | mm | 0.02 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.38121 | mm | 0.006 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 32.6 deg, position 1 | 2.8 | mm | 0.056 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 8.78989 | mm | 0.0352 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.37995 | mm | 0.006 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 14.33392 | mm | 0.0573 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.37987 | mm | 0.00717 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
