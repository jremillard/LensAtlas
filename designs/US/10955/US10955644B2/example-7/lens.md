# Zoom lens, 21 elements, 102.59 to 394.28 mm, f/4.6

- lens: US10955644B2/example-7
- source: US10955644B2
- example: Example 7, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 102.59 to 394.28
- f_number: 4.6
- half_field_deg: 5.96 to 1.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom optical system, image pickup optical
system, and image pickup apparatus using the same". It has 21 elements and 2 aspheric surfaces. The
focal length is 102.59 to 394.28 mm at f/4.6, with a half field of 5.96 to 1.55 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d10 | d25 | d28 | d31 | d36 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 102.59 | 4.6 | 5.965 | 3 | 83.39 | 6.02 | 28.54 | 10.29 | 29.91 |
| 2 | 201.16 | 4.6 | 3.04 | 48 | 38.39 | 9.58 | 21.42 | 13.85 | 29.89 |
| 3 | 394.28 | 4.6 | 1.555 | 84.89 | 1.5 | 3 | 20.93 | 20.92 | 29.9 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 152.378 | 11.16 | 1.43875 / 94.66 | element 1 |
| 2 | -785.028 | 0.2 | air |  |
| 3 | 107.267 | 3.67 | 1.834 / 37.16 | element 2 |
| 4 | 72.391 | 14.2 | 1.43875 / 94.66 | element 3 |
| 5 | 604.702 | d5 | air |  |
| 6 | -1338.874 | 2.2 | 1.497 / 81.54 | element 4 |
| 7 | 37.645 | 7.5 | 1.85478 / 24.8 | element 5 |
| 8 | 49.297 | 4.93 | air |  |
| 9 | -120.261 | 1.8 | 1.72916 / 54.68 | element 6 |
| 10 | 205.458 | d10 | air |  |
| 11 | 56.079 | 6.68 | 1.70154 / 41.24 | element 7 |
| 12 | -596.574 | 2.18 | air |  |
| 13 | 32.396 | 6.8 | 1.497 / 81.54 | element 8 |
| 14 | 231.943 | 2.51 | air |  |
| 15 | infinity | 2.06 | air | stop |
| 16 | -2717.224 | 3.43 | 2.001 / 29.13 | element 9 |
| 17 | 24.925 | 9.01 | 1.497 / 81.54 | element 10 |
| 18 | -130.226 | 4 | air | asphere |
| 19 | -149.974 | 3.6 | 1.801 / 34.97 | element 11 |
| 20 | -25.965 | 1.15 | 1.72916 / 54.68 | element 12 |
| 21 | 286.035 | 1 | air |  |
| 22 | -162.449 | 1.15 | 1.788 / 47.37 | element 13 |
| 23 | 76.64 | 3.5 | air |  |
| 24 | 27.617 | 6.5 | 1.61881 / 63.85 | element 14, asphere |
| 25 | -51.577 | d25 | air |  |
| 26 | 116.518 | 1 | 1.6968 / 55.53 | element 15 |
| 27 | 18.394 | 2.08 | 1.8081 / 22.76 | element 16 |
| 28 | 23.229 | d28 | air |  |
| 29 | 329.309 | 2 | 1.72825 / 28.46 | element 17 |
| 30 | -111.463 | 1 | 1.7725 / 49.6 | element 18 |
| 31 | 38.131 | d31 | air |  |
| 32 | 67.421 | 4.5 | 1.8081 / 22.76 | element 19 |
| 33 | -42.397 | 0.2 | air |  |
| 34 | -62.211 | 3.6 | 1.84666 / 23.78 | element 20 |
| 35 | -24.445 | 1.5 | 1.94595 / 17.98 | element 21 |
| 36 | -419.264 | d36 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 18 | 0 | -7.33808E-07 | 8.57504E-09 | -5.7995E-12 |
| 24 | 0 | -1.36872E-05 | 1.75165E-09 | -7.90166E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 102.59 | mm | 0.41 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 201.16 | mm | 0.805 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 394.28 | mm | 1.58 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
