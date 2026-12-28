# Zoom lens, 12 elements, 4.4 to 21.12 mm, f/1.44 to 2.4

- lens: US8804249B2/example-6
- source: US8804249B2
- example: Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.4 to 21.12
- f_number: 1.44 to 2.4
- half_field_deg: 42.17 to 10.27
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus using the
same". It has 12 elements and 6 aspheric surfaces. The focal length is 4.4 to 21.12 mm at f/1.44 to
2.4, with a half field of 42.17 to 10.27 degrees. The table gives 3 positions.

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
| 1 | 4.4 | 1.44 | 42.175 | 0.3 | 19.47 | 2.96 | 4.67 |
| 2 | 9.64 | 1.92 | 22.52 | 5.08 | 5.87 | 5.84 | 7.31 |
| 3 | 21.12 | 2.4 | 10.265 | 14.86 | 1.62 | 12.62 | 7 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.293 | 0.6 | 1.94595 / 17.98 | element 1 |
| 2 | 20 | 3.54 | 1.7725 / 49.6 | element 2 |
| 3 | 158.452 | d3 | air |  |
| 4 | 99.461 | 0.4 | 1.883 / 40.76 | element 3 |
| 5 | 6.737 | 4.06 | air |  |
| 6 | -31.77 | 0.4 | 1.7432 / 49.34 | element 4, asphere |
| 7 | 32.347 | 1.79 | air | asphere |
| 8 | 45.949 | 1.35 | 1.94595 / 17.98 | element 5 |
| 9 | -58.493 | d9 | air |  |
| 10 | infinity | 0.1 | air | stop |
| 11 | 10.236 | 2.13 | 1.85135 / 40.1 | element 6, asphere |
| 12 | 138.581 | 0.1 | air | asphere |
| 13 | 21.486 | 0.89 | 1.618 / 63.33 | element 7 |
| 14 | 31.876 | 0.1 | air |  |
| 15 | 9.914 | 1.18 | 1.883 / 40.76 | element 8 |
| 16 | 14.798 | 0.4 | 1.8081 / 22.76 | element 9 |
| 17 | 6.255 | 2.28 | air |  |
| 18 | -58.054 | 0.4 | 1.80518 / 25.42 | element 10 |
| 19 | 10.95 | 2.5 | 1.58313 / 59.38 | element 11 |
| 20 | -12.289 | d20 | air | asphere |
| 21 | 10.01 | 2.2 | 1.497 / 81.54 | element 12, asphere |
| 22 | 70 | d22 | air |  |
| 23 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 24 | infinity | 0.5 | air |  |
| 25 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 26 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -3.84113E-04 | 1.07108E-05 | -1.79993E-07 | -1.90529E-09 |
| 7 | 0 | -5.39129E-04 | 1.41688E-05 | -3.91232E-07 | 1.88868E-09 |
| 11 | 0 | -6.89492E-05 | 1.3906E-06 | -2.84601E-08 | 3.1607E-10 |
| 12 | 0 | 8.86529E-05 | 1.43992E-06 | -1.35507E-08 | 0 |
| 20 | 0 | 9.99836E-06 | -6.11239E-07 | 2.19352E-08 | 0 |
| 21 | 0 | -5.80993E-05 | -2.61814E-07 | 1.12095E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.4 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 9.64 | mm | 0.0386 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 21.12 | mm | 0.0845 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
