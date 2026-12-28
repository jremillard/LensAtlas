# Zoom lens, 9 elements, 5.91 to 28.36 mm, f/2.58 to 4.03

- lens: US8804249B2/example-9
- source: US8804249B2
- example: Example 9, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.91 to 28.36
- f_number: 2.58 to 4.03
- half_field_deg: 38.8 to 9.02
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus using the
same". It has 9 elements and 4 aspheric surfaces. The focal length is 5.91 to 28.36 mm at f/2.58 to
4.03, with a half field of 38.8 to 9.02 degrees. The table gives 3 positions.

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
| 1 | 5.91 | 2.58 | 38.805 | 0.3 | 18 | 7.01 | 3.6 |
| 2 | 12.94 | 3.29 | 19.78 | 5.33 | 6.19 | 7.31 | 7.57 |
| 3 | 28.36 | 4.03 | 9.015 | 13.71 | 1 | 11.26 | 8.87 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.285 | 0.7 | 1.92286 / 18.9 | element 1 |
| 2 | 19.5 | 3.08 | 1.72916 / 54.68 | element 2 |
| 3 | 227.353 | d3 | air |  |
| 4 | 74.293 | 0.5 | 1.883 / 40.76 | element 3 |
| 5 | 7.402 | 4.1 | air |  |
| 6 | -22.919 | 0.4 | 1.7432 / 49.34 | element 4, asphere |
| 7 | 53.882 | 0.2 | air |  |
| 8 | 16.288 | 1.4 | 1.94595 / 17.98 | element 5 |
| 9 | 60.308 | d9 | air |  |
| 10 | infinity | 0.1 | air | stop |
| 11 | 8.262 | 2.5 | 1.7432 / 49.29 | element 6, asphere |
| 12 | -66.482 | 0.1 | air | asphere |
| 13 | 7.052 | 1.49 | 1.883 / 40.76 | element 7 |
| 14 | 17.757 | 0.4 | 1.92286 / 20.88 | element 8 |
| 15 | 4.803 | d15 | air |  |
| 16 | 12.667 | 1.4 | 1.52542 / 55.78 | element 9, asphere |
| 17 | 107.953 | d17 | air |  |
| 18 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 19 | infinity | 0.5 | air |  |
| 20 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -1.81414E-05 | -1.43485E-06 | 2.68348E-08 | -5.55413E-10 |
| 11 | 0 | -1.45898E-05 | 3.03E-06 | 5.19464E-07 | 0 |
| 12 | 0 | 3.0016E-04 | 5.34465E-06 | 7.73346E-07 | 0 |
| 16 | 0 | -1.48328E-04 | 9.66244E-07 | -1.64796E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.91 | mm | 0.0236 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 12.94 | mm | 0.0518 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 28.36 | mm | 0.113 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
