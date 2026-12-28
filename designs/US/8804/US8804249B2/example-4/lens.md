# Zoom lens, 10 elements, 4.7 to 18.14 mm, f/1.85 to 2.74

- lens: US8804249B2/example-4
- source: US8804249B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.7 to 18.14
- f_number: 1.85 to 2.74
- half_field_deg: 39.94 to 11.81
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus using the
same". It has 10 elements and 4 aspheric surfaces. The focal length is 4.7 to 18.14 mm at f/1.85 to
2.74, with a half field of 39.94 to 11.81 degrees. The table gives 3 positions.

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
| 1 | 4.7 | 1.85 | 39.935 | 0.3 | 16.02 | 2.6 | 4.18 |
| 2 | 8.8 | 2.2 | 23.985 | 4.19 | 6.77 | 4.12 | 5.71 |
| 3 | 18.14 | 2.74 | 11.81 | 11.04 | 1 | 6.81 | 7.64 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.973 | 0.8 | 1.92286 / 18.9 | element 1 |
| 2 | 22.117 | 2.32 | 1.83481 / 42.71 | element 2 |
| 3 | 1672.968 | d3 | air |  |
| 4 | 104.014 | 0.4 | 1.883 / 40.76 | element 3 |
| 5 | 6.725 | 3.47 | air |  |
| 6 | -27.333 | 0.4 | 1.91082 / 35.25 | element 4 |
| 7 | 27.766 | 0.2 | air |  |
| 8 | 15.706 | 1.76 | 1.92286 / 18.9 | element 5 |
| 9 | -110.264 | d9 | air |  |
| 10 | infinity | 0.1 | air | stop |
| 11 | 6.684 | 1.97 | 1.7432 / 49.29 | element 6, asphere |
| 12 | -67.29 | 0.15 | air | asphere |
| 13 | 10.215 | 1.41 | 1.883 / 40.76 | element 7 |
| 14 | 67.982 | 0.4 | 1.8081 / 22.76 | element 8 |
| 15 | 4.668 | 1.52 | air |  |
| 16 | -22.324 | 1.13 | 1.497 / 81.54 | element 9 |
| 17 | -9.783 | d17 | air | asphere |
| 18 | 10.621 | 1.21 | 1.52542 / 55.78 | element 10, asphere |
| 19 | 32.348 | d19 | air |  |
| 20 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.5 | air |  |
| 22 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 23 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 0 | -2.59888E-04 | -5.49558E-06 | 0 |
| 12 | 0 | 3.38578E-04 | -7.18624E-06 | 1.68226E-07 |
| 17 | 0 | -1.7679E-04 | 5.4367E-06 | 0 |
| 18 | 0 | -1.49136E-04 | 1.75767E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.7 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 8.8 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 18.14 | mm | 0.0726 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
