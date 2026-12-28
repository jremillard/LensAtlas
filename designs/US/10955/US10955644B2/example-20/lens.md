# Zoom lens, 22 elements, 152.21 to 389.97 mm, f/4.56

- lens: US10955644B2/example-20
- source: US10955644B2
- example: Example 20, TABLE-US-00022 in text.md
- type: zoom lens
- elements: 22
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 152.21 to 389.97
- f_number: 4.56
- half_field_deg: 4.08 to 1.59
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom optical system, image pickup optical
system, and image pickup apparatus using the same". It has 22 elements and 2 aspheric surfaces. The
focal length is 152.21 to 389.97 mm at f/4.56, with a half field of 4.08 to 1.59 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d10 | d19 | d21 | d24 | d38 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 152.21 | 4.56 | 4.085 | 29.11 | 75.02 | 4.03 | 11.57 | 17.23 | 28.65 |
| 2 | 238.78 | 4.56 | 2.6 | 61.87 | 37.39 | 8.9 | 12.07 | 16.73 | 28.65 |
| 3 | 389.97 | 4.56 | 1.595 | 95.64 | 1.5 | 11.02 | 5.5 | 23.3 | 28.6 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 182.793 | 8.9 | 1.48749 / 70.23 | element 1 |
| 2 | -773.063 | 0.4 | air |  |
| 3 | 128.644 | 3 | 1.72047 / 34.71 | element 2 |
| 4 | 80.92 | 11.75 | 1.43875 / 94.66 | element 3 |
| 5 | 398.021 | d5 | air |  |
| 6 | 288.158 | 2.2 | 1.48749 / 70.23 | element 4 |
| 7 | 42.798 | 7.1 | 1.84666 / 23.78 | element 5 |
| 8 | 53.816 | 5.61 | air |  |
| 9 | -114.243 | 1.8 | 1.72916 / 54.68 | element 6 |
| 10 | 360.334 | d10 | air |  |
| 11 | 54.948 | 7.25 | 1.744 / 44.78 | element 7 |
| 12 | 4333.735 | 0.73 | air |  |
| 13 | 35.207 | 9.32 | 1.497 / 81.54 | element 8 |
| 14 | -188.319 | 2.53 | 1.734 / 51.47 | element 9 |
| 15 | 31.337 | 6.91 | air |  |
| 16 | 73.418 | 2 | 1.85478 / 24.8 | element 10 |
| 17 | 36.736 | 4.94 | 1.497 / 81.54 | element 11 |
| 18 | 70.971 | 4.37 | air |  |
| 19 | infinity | d19 | air | stop |
| 20 | 33.391 | 8.93 | 1.497 / 81.54 | element 12, asphere |
| 21 | -71.853 | d21 | air | asphere |
| 22 | 2769.769 | 1 | 1.72916 / 54.68 | element 13 |
| 23 | 25.306 | 2 | 1.85478 / 24.8 | element 14 |
| 24 | 31.785 | d24 | air |  |
| 25 | 142.096 | 1.2 | 1.7552 / 27.51 | element 15 |
| 26 | 45.141 | 2.9 | air |  |
| 27 | 45.692 | 4.2 | 1.51633 / 64.14 | element 16 |
| 28 | -49.767 | 3 | air |  |
| 29 | 118.585 | 2.8 | 1.85478 / 24.8 | element 17 |
| 30 | -80.427 | 1 | 1.59282 / 68.63 | element 18 |
| 31 | 47.402 | 1.84 | air |  |
| 32 | -101.774 | 1 | 1.7725 / 49.6 | element 19 |
| 33 | 45.971 | 3 | air |  |
| 34 | 46.082 | 3.7 | 1.673 / 38.15 | element 20 |
| 35 | 270.819 | 30 | air |  |
| 36 | 40.511 | 6 | 1.74951 / 35.33 | element 21 |
| 37 | -51.068 | 1.5 | 1.80518 / 25.42 | element 22 |
| 38 | 74.717 | d38 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 20 | 0 | -3.75524E-06 | -2.17024E-09 | -4.07174E-12 |
| 21 | 0 | 1.48614E-06 | -2.09476E-09 | -9.6541E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 152.21 | mm | 0.609 | printed | TABLE-US-00022 or the text next to it |
| f_2 | focal length | position 2 | 238.78 | mm | 0.955 | printed | TABLE-US-00022 or the text next to it |
| f_3 | focal length | position 3 | 389.97 | mm | 1.56 | printed | TABLE-US-00022 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
