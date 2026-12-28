# Zoom lens, 12 elements, 6.07 to 63.12 mm, f/2.83 to 2.84

- lens: US9188770B2/example-2
- source: US9188770B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.07 to 63.12
- f_number: 2.83 to 2.84
- half_field_deg: 38.69 to 4.04
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 12 elements and 5 aspheric surfaces. The focal length is 6.07 to 63.12 mm at
f/2.83 to 2.84, with a half field of 38.69 to 4.04 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d19 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.07 | 2.83 | 38.685 | 1 | 22.02 | 1.24 | 3.54 | 6.66 |
| 2 | 19.63 | 2.84 | 12.91 | 13.85 | 7.85 | 6.79 | 4.79 | 3.9 |
| 3 | 63.12 | 2.84 | 4.04 | 26.11 | 1.62 | 7.84 | 8.4 | 1.66 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.307 | 1 | 1.84666 / 23.78 | element 1 |
| 2 | 30.737 | 4.28 | 1.497 / 81.54 | element 2 |
| 3 | -401.369 | 0.18 | air |  |
| 4 | 26.342 | 2.83 | 1.497 / 81.54 | element 3 |
| 5 | 65.92 | d5 | air |  |
| 6 | 116.602 | 0.4 | 1.883 / 40.76 | element 4 |
| 7 | 8.895 | 3.15 | air |  |
| 8 | -12.156 | 0.4 | 1.7725 / 49.6 | element 5 |
| 9 | 36.438 | 0.25 | air |  |
| 10 | 24.562 | 1.21 | 2.103 / 18.05 | element 6, asphere |
| 11 | -110.435 | d11 | air |  |
| 12 | infinity | 0.66 | air | stop |
| 13 | 11.124 | 3.08 | 1.72903 / 54.04 | element 7, asphere |
| 14 | -32.464 | 0.12 | air | asphere |
| 15 | 18.451 | 1.81 | 1.51633 / 64.14 | element 8 |
| 16 | 45.329 | 0.71 | 1.84666 / 23.78 | element 9 |
| 17 | 9.344 | 1.14 | air |  |
| 18 | 21.264 | 3.34 | 1.497 / 81.54 | element 10 |
| 19 | -11.666 | d19 | air |  |
| 20 | -226.2 | 0.4 | 1.53071 / 55.6 | element 11 |
| 21 | 8.496 | d21 | air | asphere |
| 22 | 21.305 | 2.4 | 1.53071 / 55.6 | element 12 |
| 23 | -19.973 | d23 | air | asphere |
| 24 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 25 | infinity | 0.4 | air |  |
| 26 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 27 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | -1.1392E-05 | -2.03573E-07 | 0 |
| 13 | 0 | -8.31293E-05 | 5.94132E-07 | 0 |
| 14 | 0 | 1.87727E-04 | 2.01285E-07 | 0 |
| 21 | 0 | 1.93076E-05 | 0 | 0 |
| 23 | 0 | 3.46753E-05 | -1.5735E-06 | 5.6045E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.07 | mm | 0.0243 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 19.63 | mm | 0.0785 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 63.12 | mm | 0.252 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
