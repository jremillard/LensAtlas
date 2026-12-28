# Zoom lens, 10 elements, 5.176 to 24.805 mm, f/2.88 to 5.15

- lens: US7333274B2/example-5
- source: US7333274B2
- example: Example 5, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.176 to 24.805
- f_number: 2.88 to 5.15
- half_field_deg: 42.69 to 9.94
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Image taking apparatus equipped with a zoom
lens system". It has 10 elements and 4 aspheric surfaces. The focal length is 5.176 to 24.805 mm at
f/2.88 to 5.15, with a half field of 42.69 to 9.94 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d11 | d18 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 5.176 | 2.88 | 42.69 | 0.8 | 16.53 | 5.12 | 2.56 |
| 2 | 10.986 | 3.97 | 21.66 | 6.59 | 7.48 | 11.35 | 1.21 |
| 3 | 24.805 | 5.15 | 9.94 | 16.5 | 1.63 | 17.13 | 0.67 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.707 | 1 | 1.92286 / 20.88 | element 1 |
| 2 | 18.015 | 3.3 | 1.83481 / 42.71 | element 2 |
| 3 | 60.544 | d3 | air |  |
| 4 | 57.833 | 0.9 | 2.0033 / 28.27 | element 3 |
| 5 | 8.459 | 2.48 | air |  |
| 6 | -618.227 | 0.85 | 1.83481 / 42.71 | element 4 |
| 7 | 15.9 | 2 | air |  |
| 8 | -15.536 | 0.8 | 1.83481 / 42.71 | element 5 |
| 9 | -100.493 | 0.1 | air |  |
| 10 | 27.85 | 2.2 | 1.92286 / 20.88 | element 6 |
| 11 | -23.473 | d11 | air |  |
| 12 | infinity | 1 | air | stop |
| 13 | 6.635 | 2 | 1.51633 / 64.14 | element 7, asphere |
| 14 | -54.631 | 0.2 | air | asphere |
| 15 | 8.049 | 2.3 | 1.497 / 81.54 | element 8 |
| 16 | -45.221 | 0.21 | air |  |
| 17 | 10.405 | 0.8 | 1.84666 / 23.78 | element 9 |
| 18 | 3.971 | d18 | air |  |
| 19 | -22.577 | 2.3 | 1.58313 / 59.46 | element 10, asphere |
| 20 | -7.318 | d20 | air | asphere |
| 21 | infinity | 0.95 | 1.54771 / 62.84 |  |
| 22 | infinity | 0.6 | air |  |
| 23 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 24 | infinity | 0.99 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | -0.14 | -3.58156E-04 | 8.05105E-06 | -7.18267E-07 | 3.411E-08 |
| 14 | 35.123 | 3.46111E-04 | 9.71315E-06 | -4.529E-07 | 3.024E-08 |
| 19 | 0 | -2.45198E-04 | -2.66338E-05 | 8.1248E-07 | 0 |
| 20 | 0 | 5.72566E-04 | -1.60688E-05 | -6.28136E-10 | 1.30159E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.176 | mm | 0.0207 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 10.986 | mm | 0.0439 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 24.805 | mm | 0.0992 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
