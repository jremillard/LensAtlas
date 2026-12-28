# Zoom lens, 19 elements, 102 to 392.05 mm, f/4.48 to 5.75

- lens: US10955644B2/example-30
- source: US10955644B2
- example: Example 30, TABLE-US-00032 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 102 to 392.05
- f_number: 4.48 to 5.75
- half_field_deg: 6.03 to 1.56
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom optical system, image pickup optical
system, and image pickup apparatus using the same". It has 19 elements and 3 aspheric surfaces. The
focal length is 102 to 392.05 mm at f/4.48 to 5.75, with a half field of 6.03 to 1.56 degrees. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 23.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d25 | d28 | d30 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 102 | 4.48 | 6.025 | 2.5 | 73.51 | 7.24 | 4.95 | 25.92 | 12.1 |
| 2 | 200.04 | 5 | 3.06 | 41.23 | 34.25 | 7.77 | 8.78 | 22.42 | 11.78 |
| 3 | 392.05 | 5.75 | 1.565 | 70.13 | 1.5 | 11.62 | 2.99 | 24.99 | 14.99 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 103.839 | 9.5 | 1.48749 / 70.23 | element 1 |
| 2 | -3553.791 | 0.2 | air |  |
| 3 | 99.088 | 2.6 | 1.8045 / 39.64 | element 2 |
| 4 | 55.878 | 12.3 | 1.43875 / 94.66 | element 3 |
| 5 | 691.346 | d5 | air |  |
| 6 | 509.75 | 2.2 | 1.618 / 63.4 | element 4 |
| 7 | 33.065 | 5.21 | 1.85478 / 24.8 | element 5 |
| 8 | 53.098 | 4.21 | air |  |
| 9 | -85.112 | 1.8 | 1.6968 / 55.53 | element 6 |
| 10 | 156.979 | d10 | air |  |
| 11 | 51.369 | 6 | 1.71999 / 50.23 | element 7 |
| 12 | -1297.362 | d12 | air |  |
| 13 | 31.119 | 6.77 | 1.497 / 81.54 | element 8 |
| 14 | 289.694 | 3.1 | air |  |
| 15 | -667.118 | 1.5 | 2.001 / 29.13 | element 9 |
| 16 | 33.024 | 6.75 | 1.497 / 81.54 | element 10 |
| 17 | -103.992 | 3.5 | air | asphere |
| 18 | 116.339 | 3.7 | 1.8 / 29.84 | element 11 |
| 19 | -35.778 | 1.15 | 1.79952 / 42.22 | element 12 |
| 20 | 49.258 | 2.25 | air |  |
| 21 | -150.479 | 1.15 | 1.79952 / 42.22 | element 13 |
| 22 | 132.407 | 7.48 | air |  |
| 23 | infinity | 1.5 | air | stop |
| 24 | 26.166 | 5.5 | 1.61881 / 63.85 | element 14, asphere |
| 25 | -117.137 | d25 | air | asphere |
| 26 | 139.677 | 1 | 1.6968 / 55.53 | element 15 |
| 27 | 17.208 | 2.2 | 1.8081 / 22.76 | element 16 |
| 28 | 21.667 | d28 | air |  |
| 29 | -96.555 | 1 | 1.7725 / 49.6 | element 17 |
| 30 | 59.001 | d30 | air |  |
| 31 | 104.432 | 5 | 1.68893 / 31.07 | element 18 |
| 32 | -24.041 | 0.2 | air |  |
| 33 | -24.13 | 1.5 | 1.94595 / 17.98 | element 19 |
| 34 | -37.995 | 37.12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 17 | 0 | 3.44088E-06 | -3.2506E-09 | 8.76064E-13 |
| 24 | 0 | -6.00773E-06 | -5.56644E-09 | 1.21892E-11 |
| 25 | 0 | 4.89884E-06 | 1.83191E-09 | 4.21625E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 102 | mm | 0.408 | printed | TABLE-US-00032 or the text next to it |
| f_2 | focal length | position 2 | 200.04 | mm | 0.8 | printed | TABLE-US-00032 or the text next to it |
| f_3 | focal length | position 3 | 392.05 | mm | 1.57 | printed | TABLE-US-00032 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
