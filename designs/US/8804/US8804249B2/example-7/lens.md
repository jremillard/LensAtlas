# Zoom lens, 9 elements, 6.1 to 23.42 mm, f/2.35 to 3.26

- lens: US8804249B2/example-7
- source: US8804249B2
- example: Example 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.1 to 23.42
- f_number: 2.35 to 3.26
- half_field_deg: 37.89 to 10.89
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus using the
same". It has 9 elements and 4 aspheric surfaces. The focal length is 6.1 to 23.42 mm at f/2.35 to
3.26, with a half field of 37.89 to 10.89 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d9 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 6.1 | 2.35 | 37.89 | 0.3 | 18 | 7.29 | 2.8 |
| 2 | 11.83 | 2.72 | 21.415 | 4.7 | 7.11 | 7.35 | 5.79 |
| 3 | 23.42 | 3.26 | 10.895 | 10.45 | 1 | 9.71 | 7.81 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.117 | 0.6 | 1.92286 / 18.9 | element 1 |
| 2 | 19 | 3.04 | 1.6968 / 55.53 | element 2 |
| 3 | 567.677 | d3 | air |  |
| 4 | 158.228 | 0.5 | 1.883 / 40.76 | element 3 |
| 5 | 8.057 | 4.3 | air |  |
| 6 | -23.534 | 0.4 | 1.7432 / 49.34 | element 4, asphere |
| 7 | 52.059 | 0.2 | air |  |
| 8 | 17.996 | 1.4 | 1.92286 / 18.9 | element 5 |
| 9 | 108.881 | d9 | air |  |
| 10 | infinity | 0.1 | air | stop |
| 11 | 9.561 | 2.49 | 1.7432 / 49.29 | element 6, asphere |
| 12 | -42.664 | 0.1 | air | asphere |
| 13 | 8.376 | 2.09 | 1.883 / 40.76 | element 7 |
| 14 | -261.069 | 0.4 | 1.8081 / 22.76 | element 8 |
| 15 | 4.98 | d15 | air |  |
| 16 | 12.097 | 1.6 | 1.52542 / 55.78 | element 9, asphere |
| 17 | 107.953 | d17 | air |  |
| 18 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 19 | infinity | 0.5 | air |  |
| 20 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -1.51119E-05 | -1.33372E-06 | 2.50393E-08 | -3.94915E-10 |
| 11 | 0 | -1.38545E-04 | -5.62868E-07 | 4.99891E-08 | 0 |
| 12 | 0 | 7.32966E-05 | 5.50415E-07 | 4.47338E-08 | 0 |
| 16 | 0 | -1.54731E-04 | 4.0733E-07 | 3.77271E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.1 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 11.83 | mm | 0.0473 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 23.42 | mm | 0.0937 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
