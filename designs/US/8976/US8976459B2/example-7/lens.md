# Zoom lens, 13 elements, 4.34 to 20.83 mm, f/1.37 to 2.02

- lens: US8976459B2/example-7
- source: US8976459B2
- example: Example 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.34 to 20.83
- f_number: 1.37 to 2.02
- half_field_deg: 42.49 to 10.08
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus using the
same". It has 13 elements and 6 aspheric surfaces. The focal length is 4.34 to 20.83 mm at f/1.37 to
2.02, with a half field of 42.49 to 10.08 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d9 | d20 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 4.34 | 1.37 | 42.495 | 0.3 | 19.75 | 2.14 | 1.54 |
| 2 | 9.5 | 1.67 | 22.115 | 5.26 | 5.53 | 4.37 | 2.54 |
| 3 | 20.83 | 2.02 | 10.08 | 16 | 1.1 | 2 | 8.12 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.091 | 0.6 | 1.94595 / 17.98 | element 1 |
| 2 | 19 | 3.44 | 1.7725 / 49.6 | element 2 |
| 3 | 98.244 | d3 | air |  |
| 4 | 70.756 | 0.4 | 1.883 / 40.76 | element 3 |
| 5 | 7.213 | 4.43 | air |  |
| 6 | -27.371 | 0.4 | 1.7432 / 49.34 | element 4, asphere |
| 7 | 58.476 | 1.65 | air | asphere |
| 8 | 47.768 | 1.32 | 1.94595 / 17.98 | element 5 |
| 9 | -74.155 | d9 | air |  |
| 10 | infinity | 0.1 | air | stop |
| 11 | 8.462 | 2.35 | 1.85135 / 40.1 | element 6, asphere |
| 12 | -314.277 | 0.1 | air | asphere |
| 13 | 43.533 | 0.4 | 1.5 / 82 | element 7 |
| 14 | 43.57 | 0.1 | air |  |
| 15 | 11.985 | 1.08 | 1.883 / 40.76 | element 8 |
| 16 | 20.634 | 0.4 | 1.8081 / 22.76 | element 9 |
| 17 | 5.882 | 2.06 | air |  |
| 18 | 21.641 | 0.4 | 1.8081 / 22.76 | element 10 |
| 19 | 8.617 | 2.2 | 1.59201 / 67.02 | element 11 |
| 20 | -12.46 | d20 | air | asphere |
| 21 | 29.06 | 0.4 | 1.497 / 81.54 | element 12 |
| 22 | 11.076 | d22 | air |  |
| 23 | 11.866 | 2.5 | 1.58313 / 59.38 | element 13, asphere |
| 24 | 30 | 1.3 | air |  |
| 25 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 26 | infinity | 0.5 | air |  |
| 27 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 28 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -3.39844E-04 | 5.19733E-06 | -6.51661E-08 | -1.19572E-09 |
| 7 | 0 | -4.37848E-04 | 7.1655E-06 | -1.58783E-07 | 4.7222E-10 |
| 11 | 0 | -1.21595E-04 | 7.17284E-07 | -5.09185E-08 | 4.84229E-10 |
| 12 | 0 | 1.96881E-04 | -3.33881E-07 | -4.07449E-09 | 0 |
| 20 | 0 | 2.78021E-05 | -1.17742E-07 | -4.27695E-08 | 0 |
| 23 | 0 | -1.44164E-04 | 2.24442E-06 | -9.4401E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.34 | mm | 0.0174 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 9.5 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 20.83 | mm | 0.0833 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
