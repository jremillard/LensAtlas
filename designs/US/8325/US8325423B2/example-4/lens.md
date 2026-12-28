# Zoom lens, 11 elements, 6.06 to 18.78 mm, f/1.85 to 2.47

- lens: US8325423B2/example-4
- source: US8325423B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 6.06 to 18.78
- f_number: 1.85 to 2.47
- half_field_deg: 38.99 to 13.73
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and image pickup apparatus
using the same". It has 11 elements and 6 aspheric surfaces. The focal length is 6.06 to 18.78 mm at
f/1.85 to 2.47, with a half field of 38.99 to 13.73 degrees. The table gives 5 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d9 | d19 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 6.06 | 1.85 | 38.995 | 0.81 | 20.18 | 5.69 | 3.48 |
| 2 | 12.75 | 2.21 | 19.86 | 8.28 | 6.19 | 9.27 | 5.48 |
| 3 | 23.49 | 2.66 | 10.92 | 16.74 | 1.28 | 15.85 | 5.03 |
| 4 | 8.21 | 1.97 | 29.69 | 3.67 | 13.18 | 6.64 | 4.38 |
| 5 | 18.78 | 2.47 | 13.73 | 13.13 | 2.2 | 12.81 | 6.03 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.599 | 1 | 1.94595 / 17.98 | element 1 |
| 2 | 28.758 | 3.4 | 1.816 / 46.62 | element 2 |
| 3 | 326.912 | d3 | air |  |
| 4 | 69.595 | 1 | 1.883 / 40.76 | element 3 |
| 5 | 8.468 | 4.32 | air |  |
| 6 | -55.584 | 0.8 | 1.58313 / 59.38 | element 4, asphere |
| 7 | 20.238 | 2.05 | air | asphere |
| 8 | 23.491 | 1.57 | 1.92286 / 20.88 | element 5 |
| 9 | 143.909 | d9 | air |  |
| 10 | infinity | 0.5 | air | stop |
| 11 | 14.093 | 2.09 | 1.85135 / 40.1 | element 6, asphere |
| 12 | -220.843 | 0 | air | asphere |
| 13 | infinity | 0.1 | air |  |
| 14 | 8.187 | 2.38 | 1.6516 / 58.55 | element 7 |
| 15 | 20.827 | 0.6 | 1.7552 / 27.51 | element 8 |
| 16 | 6.246 | 1.89 | air |  |
| 17 | -35.712 | 0.6 | 1.74077 / 27.79 | element 9 |
| 18 | 12.006 | 2.6 | 1.58313 / 59.38 | element 10 |
| 19 | -11.961 | d19 | air | asphere |
| 20 | 11.612 | 2.8 | 1.497 / 81.54 | element 11, asphere |
| 21 | 90.909 | d21 | air |  |
| 22 | infinity | 0.5 | 1.54771 / 62.84 |  |
| 23 | infinity | 0.5 | air |  |
| 24 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 25 | infinity | 1.02 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.65903E-04 | -4.84257E-06 | 3.83218E-08 | -3.82278E-10 |
| 7 | 0 | 7.51457E-05 | -4.81271E-06 | 6.36274E-09 | 9.70635E-11 |
| 11 | 0 | 1.63367E-05 | 7.98464E-08 | 0 | 0 |
| 12 | 0 | 9.89562E-05 | 0 | 0 | 0 |
| 19 | 0 | 2.58997E-05 | -2.09003E-07 | 0 | 0 |
| 20 | 0 | -1.87694E-05 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.06 | mm | 0.0242 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 12.75 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 23.49 | mm | 0.094 | printed | TABLE-US-00004 or the text next to it |
| f_4 | focal length | position 4 | 8.21 | mm | 0.0328 | printed | TABLE-US-00004 or the text next to it |
| f_5 | focal length | position 5 | 18.78 | mm | 0.0751 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
