# Zoom lens, 10 elements, 8.76 to 59.59 mm, f/4.98 to 6.34

- lens: US8810916B2/example-7
- source: US8810916B2
- example: Example 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.76 to 59.59
- f_number: 4.98 to 6.34
- half_field_deg: 35.26 to 5.04
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image pickup apparatus". It has 10 elements and
3 aspheric surfaces. The focal length is 8.76 to 59.59 mm at f/4.98 to 6.34, with a half field of
35.26 to 5.04 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d8 | d11 | d14 | d16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 8.76 | 4.98 | 35.26 | 0.32 | 9.37 | 10.26 | 0.63 | 5.37 |
| 2 | 22.49 | 5.59 | 13.445 | 7.17 | 3.03 | 5.35 | 6.82 | 3.58 |
| 3 | 59.59 | 6.34 | 5.045 | 14.43 | 0.53 | 0.32 | 8.57 | 2.11 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.092 | 0.69 | 1.92286 / 20.88 | element 1 |
| 2 | 11.685 | 2.09 | 1.7432 / 49.34 | element 2 |
| 3 | 207.393 | d3 | air | asphere |
| 4 | 164.069 | 0.63 | 1.883 / 40.76 | element 3 |
| 5 | 6.908 | 1.81 | air |  |
| 6 | -12.196 | 0.63 | 1.788 / 47.37 | element 4 |
| 7 | 5.313 | 1.67 | 1.84666 / 23.78 | element 5 |
| 8 | 40.51 | d8 | air |  |
| 9 | infinity | 0.63 | air | stop |
| 10 | 14.023 | 1.17 | 1.58313 / 59.38 | element 6, asphere |
| 11 | -20.051 | d11 | air |  |
| 12 | 15.871 | 2.89 | 1.497 / 81.54 | element 7, asphere |
| 13 | -5.848 | 0.63 | 1.883 / 40.76 | element 8 |
| 14 | -8.692 | d14 | air |  |
| 15 | -38.291 | 0.63 | 1.92286 / 20.88 | element 9 |
| 16 | 12.287 | d16 | air |  |
| 17 | infinity | 0 | air |  |
| 18 | 37.408 | 2.03 | 1.75211 / 25.05 | element 10 |
| 19 | -18.946 | 15.62 | air |  |
| 20 | infinity | 1.13 | 1.51633 / 64.14 |  |
| 21 | infinity | 1.18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 6.71509E-06 | 0 | 0 |
| 10 | -8.887 | 2.5422E-04 | -5.6325E-06 | 0 |
| 12 | 0 | -1.78527E-04 | 1.25518E-06 | 7.99258E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.76 | mm | 0.035 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 35.26 deg, position 1 | 5.4 | mm | 0.108 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 22.49 | mm | 0.09 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 59.59 | mm | 0.238 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
