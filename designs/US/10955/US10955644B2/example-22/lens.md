# Zoom lens, 20 elements, 101.99 to 392.06 mm, f/4.08 to 4.58

- lens: US10955644B2/example-22
- source: US10955644B2
- example: Example 22, TABLE-US-00024 in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 101.99 to 392.06
- f_number: 4.08 to 4.58
- half_field_deg: 6.03 to 1.56
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom optical system, image pickup optical
system, and image pickup apparatus using the same". It has 20 elements and 3 aspheric surfaces. The
focal length is 101.99 to 392.06 mm at f/4.08 to 4.58, with a half field of 6.03 to 1.56 degrees.
The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d25 | d28 |
|---|---|---|---|---|---|---|---|
| 1 | 101.99 | 4.08 | 6.03 | 5.58 | 71.76 | 6.52 | 31.47 |
| 2 | 199.98 | 4.31 | 3.06 | 60.02 | 30.5 | 11.66 | 26.33 |
| 3 | 392.06 | 4.58 | 1.56 | 107.02 | 1.5 | 3.19 | 34.8 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 172.87 | 10.75 | 1.43875 / 94.66 | element 1 |
| 2 | -887.478 | 0.2 | air |  |
| 3 | 130.635 | 5.32 | 1.834 / 37.16 | element 2 |
| 4 | 85.312 | 12.9 | 1.43875 / 94.66 | element 3 |
| 5 | 678.206 | d5 | air |  |
| 6 | 538.042 | 2.2 | 1.497 / 81.54 | element 4 |
| 7 | 37.873 | 7.5 | 1.85478 / 24.8 | element 5 |
| 8 | 49.873 | 10.17 | air |  |
| 9 | -81.209 | 1.8 | 1.72916 / 54.68 | element 6 |
| 10 | 507.207 | d10 | air |  |
| 11 | 50.315 | 6.91 | 1.70154 / 41.24 | element 7 |
| 12 | 4949.561 | 0.5 | air |  |
| 13 | 32.171 | 7.31 | 1.497 / 81.54 | element 8 |
| 14 | 162.839 | 2.71 | air |  |
| 15 | infinity | 2 | air | stop |
| 16 | 383.614 | 4.47 | 2.001 / 29.13 | element 9 |
| 17 | 22.484 | 7.55 | 1.497 / 81.54 | element 10 |
| 18 | -326.723 | 4 | air | asphere |
| 19 | -162.577 | 3.6 | 1.801 / 34.97 | element 11 |
| 20 | -25.662 | 1.15 | 1.72916 / 54.68 | element 12 |
| 21 | 633.523 | 0.93 | air |  |
| 22 | -135.76 | 1.15 | 1.788 / 47.37 | element 13 |
| 23 | 69.733 | 3.5 | air |  |
| 24 | 28.749 | 7 | 1.61881 / 63.85 | element 14, asphere |
| 25 | -52.806 | d25 | air | asphere |
| 26 | 162.828 | 1.36 | 1.6968 / 55.53 | element 15 |
| 27 | 22.05 | 2.1 | 1.8081 / 22.76 | element 16 |
| 28 | 27.748 | d28 | air |  |
| 29 | -341.518 | 1 | 1.48749 / 70.23 | element 17 |
| 30 | 45.226 | 3.38 | air |  |
| 31 | 93.105 | 4.5 | 1.8081 / 22.76 | element 18 |
| 32 | -33.849 | 0.2 | air |  |
| 33 | -40.29 | 3.6 | 1.85478 / 24.8 | element 19 |
| 34 | -27.124 | 1.5 | 1.94595 / 17.98 | element 20 |
| 35 | -147.411 | 39.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 18 | 0 | -4.16816E-07 | 8.56099E-09 | -8.39631E-13 |
| 24 | 0 | -1.43628E-05 | 5.80934E-09 | -3.69606E-11 |
| 25 | 0 | -1.22432E-06 | 2.15531E-09 | -2.94013E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 101.99 | mm | 0.408 | printed | TABLE-US-00024 or the text next to it |
| f_2 | focal length | position 2 | 199.98 | mm | 0.8 | printed | TABLE-US-00024 or the text next to it |
| f_3 | focal length | position 3 | 392.06 | mm | 1.57 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
