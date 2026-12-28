# Zoom lens, 10 elements, 5.03 to 24.2 mm, f/1.84 to 2.89

- lens: US9285570B2/example-2
- source: US9285570B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.03 to 24.2
- f_number: 1.84 to 2.89
- half_field_deg: 37.62 to 8.94
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 10 elements and 4 aspheric surfaces. The focal length is 5.03 to 24.2 mm at f/1.84 to
2.89, with a half field of 37.62 to 8.94 degrees. The table gives 3 positions.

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
| 1 | 5.03 | 1.84 | 37.625 | 0.3 | 20.95 | 3.5 | 4.74 |
| 2 | 10.7 | 2.23 | 19.965 | 5.65 | 8.52 | 4.77 | 7.17 |
| 3 | 24.2 | 2.89 | 8.94 | 13.14 | 1.8 | 9.27 | 8.5 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.27 | 0.65 | 1.94595 / 17.98 | element 1 |
| 2 | 20.019 | 2.64 | 1.83481 / 42.71 | element 2 |
| 3 | 203.376 | d3 | air |  |
| 4 | 73.749 | 0.4 | 1.91082 / 35.25 | element 3 |
| 5 | 7.249 | 3.99 | air |  |
| 6 | -21.829 | 0.4 | 1.83481 / 42.71 | element 4 |
| 7 | 32.903 | 0.1 | air |  |
| 8 | 17.612 | 1.8 | 1.92286 / 18.9 | element 5 |
| 9 | -89.189 | d9 | air |  |
| 10 | infinity | 0.1 | air | stop |
| 11 | 7.51 | 2.25 | 1.7432 / 49.34 | element 6, asphere |
| 12 | -48.545 | 0.33 | air | asphere |
| 13 | 14.459 | 1.65 | 1.83481 / 42.71 | element 7 |
| 14 | -52.242 | 0.4 | 1.80518 / 25.42 | element 8 |
| 15 | 5.37 | 1.46 | air |  |
| 16 | -61.65 | 0.98 | 1.497 / 81.54 | element 9 |
| 17 | -12.375 | d17 | air | asphere |
| 18 | 13.813 | 1.6 | 1.52542 / 55.78 | element 10, asphere |
| 19 | 58.824 | d19 | air |  |
| 20 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.5 | air |  |
| 22 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 23 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 0 | -1.92439E-04 | -4.01467E-06 | -7.06408E-09 |
| 12 | 0 | 2.80184E-04 | -5.94716E-06 | 1.14233E-07 |
| 17 | 0 | -2.95183E-04 | 2.10662E-06 | -7.25857E-07 |
| 18 | 0 | -6.51591E-05 | 8.9221E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.03 | mm | 0.0201 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 10.7 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 24.2 | mm | 0.0968 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
