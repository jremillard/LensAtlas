# Zoom lens, 22 elements, 101.71 to 391.16 mm, f/4.32 to 5.71

- lens: US10955644B2/example-4
- source: US10955644B2
- example: Example 4, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 22
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 101.71 to 391.16
- f_number: 4.32 to 5.71
- half_field_deg: 6.01 to 1.57
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom optical system, image pickup optical
system, and image pickup apparatus using the same". It has 22 elements and one aspheric surface. The
focal length is 101.71 to 391.16 mm at f/4.32 to 5.71, with a half field of 6.01 to 1.57 degrees.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 25.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d11 | d27 | d30 | d33 |
|---|---|---|---|---|---|---|---|---|
| 1 | 101.71 | 4.32 | 6.01 | 7.22 | 78.82 | 3 | 6.38 | 9.71 |
| 2 | 199.48 | 4.66 | 3.065 | 41.83 | 38.08 | 6.2 | 3.92 | 15.11 |
| 3 | 391.16 | 5.71 | 1.57 | 58.83 | 1.5 | 2.99 | 21.6 | 20.21 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 145.311 | 3 | 1.48749 / 70.23 | element 1 |
| 2 | 120.467 | 9.38 | 1.497 / 81.54 | element 2 |
| 3 | -378.744 | 0.2 | air |  |
| 4 | 69.412 | 2.6 | 1.801 / 34.97 | element 3 |
| 5 | 50.247 | 10.3 | 1.43875 / 94.66 | element 4 |
| 6 | 122.514 | d6 | air |  |
| 7 | -885.59 | 2.2 | 1.497 / 81.54 | element 5 |
| 8 | 31.393 | 4.18 | 1.85478 / 24.8 | element 6 |
| 9 | 53.663 | 5.17 | air |  |
| 10 | -193.671 | 1.8 | 1.834 / 37.16 | element 7 |
| 11 | 82.578 | d11 | air |  |
| 12 | 53.081 | 5.6 | 1.71999 / 50.23 | element 8 |
| 13 | -843.289 | 0.5 | air |  |
| 14 | 53.912 | 7.33 | 1.59282 / 68.63 | element 9 |
| 15 | 195.079 | 0.27 | air |  |
| 16 | 42.871 | 6.89 | 1.497 / 81.54 | element 10 |
| 17 | -122.364 | 1.79 | 1.8919 / 37.13 | element 11 |
| 18 | 23.505 | 6.5 | 1.497 / 81.54 | element 12 |
| 19 | 1128.398 | 6.14 | air |  |
| 20 | 85.096 | 4 | 1.801 / 34.97 | element 13 |
| 21 | -42.481 | 1.25 | 1.71999 / 50.23 | element 14 |
| 22 | 55.655 | 6.63 | air |  |
| 23 | -75.846 | 1.2 | 1.8061 / 40.92 | element 15 |
| 24 | 97 | 7 | air |  |
| 25 | infinity | 1.5 | air | stop |
| 26 | 30.457 | 4 | 1.61881 / 63.85 | element 16, asphere |
| 27 | -70.217 | d27 | air |  |
| 28 | 213.63 | 1.2 | 1.7725 / 49.6 | element 17 |
| 29 | 19.889 | 2.03 | 1.76182 / 26.52 | element 18 |
| 30 | 30.081 | d30 | air |  |
| 31 | -1071.904 | 1.2 | 1.7725 / 49.6 | element 19 |
| 32 | 23.827 | 2.3 | 1.64769 / 33.79 | element 20 |
| 33 | 54.464 | d33 | air |  |
| 34 | 125.357 | 6 | 1.69895 / 30.13 | element 21 |
| 35 | -29.257 | 0.2 | air |  |
| 36 | -30.509 | 1.8 | 1.94595 / 17.98 | element 22 |
| 37 | -50.857 | 42.25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 26 | 0 | -8.31494E-06 | -4.96017E-09 | -1.05386E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 101.71 | mm | 0.407 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 199.48 | mm | 0.798 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 391.16 | mm | 1.56 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
