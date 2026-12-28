# Zoom lens, 13 elements, 4.4 to 21.12 mm, f/1.45 to 2.42

- lens: US8976459B2/example-2
- source: US8976459B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.4 to 21.12
- f_number: 1.45 to 2.42
- half_field_deg: 42.17 to 10.23
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus using the
same". It has 13 elements and 6 aspheric surfaces. The focal length is 4.4 to 21.12 mm at f/1.45 to
2.42, with a half field of 42.17 to 10.23 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d11 | d22 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 4.4 | 1.45 | 42.175 | 0.3 | 18.9 | 3.7 | 4.32 |
| 2 | 9.64 | 1.92 | 22.4 | 5.38 | 5.74 | 6.62 | 6.83 |
| 3 | 21.12 | 2.42 | 10.23 | 14.74 | 1.45 | 13.49 | 6.4 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.664 | 0.6 | 1.94595 / 17.98 | element 1 |
| 2 | 20 | 3.27 | 1.816 / 46.62 | element 2 |
| 3 | 166.018 | d3 | air |  |
| 4 | 104.073 | 0.7 | 1.883 / 40.76 | element 3 |
| 5 | 6.802 | 3.94 | air |  |
| 6 | -37.769 | 0.6 | 1.7432 / 49.34 | element 4, asphere |
| 7 | 23.196 | 0.81 | air | asphere |
| 8 | 74.098 | 1.02 | 1.94595 / 17.98 | element 5 |
| 9 | -167.781 | 1.22 | air |  |
| 10 | 38.32 | 1.28 | 1.94595 / 17.98 | element 6 |
| 11 | 354.031 | d11 | air |  |
| 12 | infinity | 0.1 | air | stop |
| 13 | 9.894 | 2.26 | 1.85135 / 40.1 | element 7, asphere |
| 14 | -705.214 | 0.1 | air | asphere |
| 15 | 23.438 | 0.89 | 1.618 / 63.33 | element 8 |
| 16 | 32.101 | 0.1 | air |  |
| 17 | 10.979 | 1.16 | 1.883 / 40.76 | element 9 |
| 18 | 15.689 | 0.4 | 1.8081 / 22.76 | element 10 |
| 19 | 6.338 | 1.84 | air |  |
| 20 | -41.392 | 0.4 | 1.80518 / 25.42 | element 11 |
| 21 | 11.662 | 2.5 | 1.58313 / 59.38 | element 12 |
| 22 | -11.523 | d22 | air | asphere |
| 23 | 10.213 | 2.2 | 1.497 / 81.54 | element 13, asphere |
| 24 | 70 | d24 | air |  |
| 25 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 26 | infinity | 0.5 | air |  |
| 27 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 28 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -3.45273E-04 | 7.56807E-06 | -1.18154E-07 | -1.2172E-09 |
| 7 | 0 | -5.08841E-04 | 1.04589E-05 | -2.72958E-07 | 1.45489E-09 |
| 13 | 0 | -8.7087E-05 | 1.18618E-06 | -2.26295E-08 | 0 |
| 14 | 0 | 1.05332E-04 | 1.58967E-06 | -3.03237E-08 | 0 |
| 22 | 0 | 1.40156E-05 | -8.74916E-07 | 5.11227E-08 | 0 |
| 23 | 0 | -3.98099E-05 | -3.29639E-07 | 1.94664E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.4 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 9.64 | mm | 0.0386 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 21.12 | mm | 0.0845 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
