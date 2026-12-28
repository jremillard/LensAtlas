# Zoom lens, 10 elements, 5.03 to 24.2 mm, f/1.85 to 2.83

- lens: US9285570B2/example-6
- source: US9285570B2
- example: Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.03 to 24.2
- f_number: 1.85 to 2.83
- half_field_deg: 37.65 to 8.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 10 elements and 4 aspheric surfaces. The focal length is 5.03 to 24.2 mm at f/1.85 to
2.83, with a half field of 37.65 to 8.9 degrees. The table gives 3 positions.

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
| 1 | 5.03 | 1.85 | 37.645 | 0.3 | 20.36 | 3.5 | 4.65 |
| 2 | 10.7 | 2.23 | 19.955 | 5.63 | 8.17 | 4.82 | 7.15 |
| 3 | 24.2 | 2.83 | 8.905 | 13.59 | 1.8 | 9.07 | 8.5 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.332 | 0.65 | 1.94595 / 17.98 | element 1 |
| 2 | 19.889 | 2.75 | 1.83481 / 42.71 | element 2 |
| 3 | 231.126 | d3 | air |  |
| 4 | 78.762 | 0.4 | 1.91082 / 35.25 | element 3 |
| 5 | 7.268 | 3.77 | air |  |
| 6 | -22.696 | 0.4 | 1.83481 / 42.71 | element 4 |
| 7 | 36.446 | 0.3 | air |  |
| 8 | 18.632 | 1.65 | 1.94595 / 17.98 | element 5 |
| 9 | -144.225 | d9 | air |  |
| 10 | infinity | 0.1 | air | stop |
| 11 | 8.132 | 2.19 | 1.7432 / 49.34 | element 6, asphere |
| 12 | -31.189 | 0.59 | air | asphere |
| 13 | 17.117 | 1.94 | 1.91082 / 35.25 | element 7 |
| 14 | -22.696 | 0.4 | 1.84666 / 23.78 | element 8 |
| 15 | 5.835 | 1.3 | air |  |
| 16 | -21.739 | 0.88 | 1.497 / 81.54 | element 9 |
| 17 | -10.689 | d17 | air | asphere |
| 18 | 11.532 | 1.5 | 1.52542 / 55.78 | element 10, asphere |
| 19 | 58.824 | d19 | air |  |
| 20 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.5 | air |  |
| 22 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 23 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 0 | -2.03141E-04 | -2.06946E-06 | -3.64167E-08 |
| 12 | 0 | 2.67444E-04 | -4.23733E-06 | 5.06036E-08 |
| 17 | 0 | -3.1724E-04 | 5.39901E-06 | -7.22464E-07 |
| 18 | 0 | -1.11797E-04 | 6.20333E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.03 | mm | 0.0201 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 10.7 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 24.2 | mm | 0.0968 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
