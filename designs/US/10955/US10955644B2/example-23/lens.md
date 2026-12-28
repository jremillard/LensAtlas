# Zoom lens, 21 elements, 102 to 392.13 mm, f/4.08

- lens: US10955644B2/example-23
- source: US10955644B2
- example: Example 23, TABLE-US-00025 in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 102 to 392.13
- f_number: 4.08
- half_field_deg: 6.03 to 1.56
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom optical system, image pickup optical
system, and image pickup apparatus using the same". It has 21 elements and 2 aspheric surfaces. The
focal length is 102 to 392.13 mm at f/4.08, with a half field of 6.03 to 1.56 degrees. The table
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

| position | focal length | F-number | half field (deg) | d5 | d10 | d25 | d28 |
|---|---|---|---|---|---|---|---|
| 1 | 102 | 4.08 | 6.025 | 12.94 | 97.4 | 4.27 | 32.23 |
| 2 | 199.99 | 4.08 | 3.065 | 51.47 | 43.07 | 9.32 | 27.18 |
| 3 | 392.13 | 4.08 | 1.56 | 85.77 | 4.57 | 2.99 | 33.51 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 148.261 | 16.65 | 1.43875 / 94.66 | element 1 |
| 2 | -1019.961 | 0.2 | air |  |
| 3 | 113.409 | 3.63 | 1.834 / 37.16 | element 2 |
| 4 | 74.43 | 14.24 | 1.43875 / 94.66 | element 3 |
| 5 | 675.743 | d5 | air |  |
| 6 | 478.085 | 2.36 | 1.497 / 81.54 | element 4 |
| 7 | 35.527 | 7.16 | 1.85478 / 24.8 | element 5 |
| 8 | 45.697 | 11.42 | air |  |
| 9 | -77.183 | 1.8 | 1.72916 / 54.68 | element 6 |
| 10 | 854.382 | d10 | air |  |
| 11 | 53.398 | 10 | 1.70154 / 41.24 | element 7 |
| 12 | -1854.279 | 1.51 | air |  |
| 13 | 35.452 | 6.81 | 1.497 / 81.54 | element 8 |
| 14 | 479.58 | 2.51 | air |  |
| 15 | infinity | 2.02 | air | stop |
| 16 | -374.63 | 3.42 | 2.001 / 29.13 | element 9 |
| 17 | 26.523 | 8 | 1.497 / 81.54 | element 10 |
| 18 | -106.871 | 4.66 | air | asphere |
| 19 | -190.014 | 3.67 | 1.801 / 34.97 | element 11 |
| 20 | -26.724 | 1.25 | 1.72916 / 54.68 | element 12 |
| 21 | 322.259 | 1.1 | air |  |
| 22 | -126.125 | 1.15 | 1.788 / 47.37 | element 13 |
| 23 | 82.894 | 3.5 | air |  |
| 24 | 31.074 | 9.02 | 1.61881 / 63.85 | element 14, asphere |
| 25 | -48.918 | d25 | air |  |
| 26 | 120.921 | 1.13 | 1.6968 / 55.53 | element 15 |
| 27 | 20.985 | 2.02 | 1.8081 / 22.76 | element 16 |
| 28 | 26.393 | d28 | air |  |
| 29 | 59.215 | 2 | 1.72825 / 28.46 | element 17 |
| 30 | -56.117 | 1 | 1.7725 / 49.6 | element 18 |
| 31 | 27.371 | 7.95 | air |  |
| 32 | 39.512 | 4.5 | 1.8081 / 22.76 | element 19 |
| 33 | -43.396 | 0.2 | air |  |
| 34 | -78.699 | 3.6 | 1.85478 / 24.8 | element 20 |
| 35 | -23.509 | 1.5 | 1.94595 / 17.98 | element 21 |
| 36 | 75.661 | 29.27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 18 | 0 | -3.42868E-07 | 5.46714E-09 | -1.74774E-12 |
| 24 | 0 | -1.15038E-05 | 1.97573E-09 | -2.10793E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 102 | mm | 0.408 | printed | TABLE-US-00025 or the text next to it |
| f_2 | focal length | position 2 | 199.99 | mm | 0.8 | printed | TABLE-US-00025 or the text next to it |
| f_3 | focal length | position 3 | 392.13 | mm | 1.57 | printed | TABLE-US-00025 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
