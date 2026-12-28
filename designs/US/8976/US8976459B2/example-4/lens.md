# Zoom lens, 13 elements, 4.4 to 21.12 mm, f/1.31 to 2.14

- lens: US8976459B2/example-4
- source: US8976459B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.4 to 21.12
- f_number: 1.31 to 2.14
- half_field_deg: 42.14 to 10.31
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus using the
same". It has 13 elements and 6 aspheric surfaces. The focal length is 4.4 to 21.12 mm at f/1.31 to
2.14, with a half field of 42.14 to 10.31 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d9 | d22 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 4.4 | 1.31 | 42.14 | 0.3 | 20 | 1.52 | 5.93 |
| 2 | 9.64 | 1.74 | 22.6 | 4.97 | 5.8 | 5.06 | 8.14 |
| 3 | 21.12 | 2.14 | 10.31 | 15.73 | 1.45 | 11.9 | 7.32 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.157 | 0.6 | 1.94595 / 17.98 | element 1 |
| 2 | 20 | 3.52 | 1.7725 / 49.6 | element 2 |
| 3 | 115.717 | d3 | air |  |
| 4 | 78.736 | 0.4 | 1.883 / 40.76 | element 3 |
| 5 | 7.004 | 4.15 | air |  |
| 6 | -26.093 | 0.4 | 1.7432 / 49.34 | element 4, asphere |
| 7 | 41.118 | 1.61 | air | asphere |
| 8 | 44.604 | 1.37 | 1.94595 / 17.98 | element 5 |
| 9 | -62.307 | d9 | air |  |
| 10 | infinity | 0.1 | air | stop |
| 11 | 9.227 | 2.6 | 1.85135 / 40.1 | element 6, asphere |
| 12 | 961.126 | 0.1 | air | asphere |
| 13 | 18.17 | 0.4 | 1.76182 / 26.52 | element 7 |
| 14 | 17.828 | 0.1 | air |  |
| 15 | 10.323 | 0.75 | 1.883 / 40.76 | element 8 |
| 16 | 9.568 | 0.4 | 1.8081 / 22.76 | element 9 |
| 17 | 6.286 | 2.45 | air |  |
| 18 | -25.701 | 0.4 | 1.78472 / 25.68 | element 10 |
| 19 | 9.205 | 2.18 | 1.59201 / 67.02 | element 11 |
| 20 | -21.267 | 0.1 | air |  |
| 21 | -481.785 | 1.47 | 1.7432 / 49.34 | element 12 |
| 22 | -16.676 | d22 | air | asphere |
| 23 | 11.79 | 2.2 | 1.497 / 81.54 | element 13, asphere |
| 24 | 70 | d24 | air |  |
| 25 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 26 | infinity | 0.5 | air |  |
| 27 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 28 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -9.16653E-05 | -8.86231E-07 | 6.04505E-08 | -2.40563E-09 |
| 7 | 0 | -2.28373E-04 | 1.05144E-06 | -4.52591E-08 | -7.44012E-10 |
| 11 | 0 | -9.21278E-05 | 1.59146E-07 | -2.07857E-08 | 3.49112E-10 |
| 12 | 0 | 1.21111E-04 | -3.99859E-07 | 1.39955E-08 | 0 |
| 22 | 0 | -5.72085E-05 | -1.30176E-07 | -1.55534E-08 | 0 |
| 23 | 0 | -4.70865E-05 | -2.90721E-08 | 1.22122E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.4 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 9.64 | mm | 0.0386 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 21.12 | mm | 0.0845 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
