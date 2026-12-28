# Zoom lens, 20 elements, 102.57 to 394.21 mm, f/4.6 to 5.78

- lens: US10955644B2/example-3
- source: US10955644B2
- example: Example 3, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 102.57 to 394.21
- f_number: 4.6 to 5.78
- half_field_deg: 5.97 to 1.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom optical system, image pickup optical
system, and image pickup apparatus using the same". It has 20 elements and 3 aspheric surfaces. The
focal length is 102.57 to 394.21 mm at f/4.6 to 5.78, with a half field of 5.97 to 1.55 degrees. The
table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d25 | d28 | d30 | d35 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 102.57 | 4.6 | 5.975 | 2 | 72 | 7.14 | 30.11 | 9.47 | 32.51 |
| 2 | 201.12 | 5.03 | 3.04 | 41.29 | 32.71 | 10.72 | 24.85 | 11.15 | 32.5 |
| 3 | 394.21 | 5.78 | 1.555 | 72.15 | 1.5 | 3 | 29.68 | 14.04 | 32.51 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 110.146 | 9 | 1.48749 / 70.23 | element 1 |
| 2 | -5329.944 | 0.2 | air |  |
| 3 | 95.949 | 3 | 1.834 / 37.16 | element 2 |
| 4 | 59.408 | 11.8 | 1.43875 / 94.66 | element 3 |
| 5 | 601.89 | d5 | air |  |
| 6 | -1553.067 | 2 | 1.59349 / 67 | element 4 |
| 7 | 33.555 | 6 | 1.85478 / 24.8 | element 5 |
| 8 | 55.229 | 3.31 | air |  |
| 9 | -127.893 | 1.8 | 1.788 / 47.37 | element 6 |
| 10 | 135.513 | d10 | air |  |
| 11 | 48.57 | 6.51 | 1.70154 / 41.24 | element 7 |
| 12 | -611.019 | 3.3 | air |  |
| 13 | 34.258 | 6.8 | 1.497 / 81.54 | element 8 |
| 14 | 321.779 | 2.5 | air |  |
| 15 | infinity | 2.03 | air | stop |
| 16 | -161.311 | 2 | 2.001 / 29.13 | element 9 |
| 17 | 27.417 | 8 | 1.497 / 81.54 | element 10 |
| 18 | -108.979 | 5.97 | air | asphere |
| 19 | -108.99 | 3.68 | 1.8 / 29.84 | element 11 |
| 20 | -25.777 | 1.15 | 1.6968 / 55.53 | element 12 |
| 21 | -320.517 | 0.7 | air |  |
| 22 | -127.67 | 1.15 | 1.801 / 34.97 | element 13 |
| 23 | 68.128 | 3.5 | air |  |
| 24 | 25.918 | 6.72 | 1.61881 / 63.85 | element 14, asphere |
| 25 | -52.713 | d25 | air | asphere |
| 26 | 112.714 | 1 | 1.6968 / 55.53 | element 15 |
| 27 | 18.825 | 2.05 | 1.8081 / 22.76 | element 16 |
| 28 | 23.129 | d28 | air |  |
| 29 | -169.801 | 1 | 1.7725 / 49.6 | element 17 |
| 30 | 46.489 | d30 | air |  |
| 31 | 98.622 | 4.5 | 1.8081 / 22.76 | element 18 |
| 32 | -36.834 | 0.77 | air |  |
| 33 | -48.261 | 3.6 | 1.84666 / 23.78 | element 19 |
| 34 | -23.512 | 1.5 | 1.94595 / 17.98 | element 20 |
| 35 | -96.087 | d35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 18 | 0 | -3.39307E-06 | 4.81854E-09 | -2.42826E-12 |
| 24 | 0 | -1.43449E-05 | -3.91171E-09 | -6.32139E-12 |
| 25 | 0 | 2.71199E-06 | -5.56805E-09 | 5.29659E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 102.57 | mm | 0.41 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 201.12 | mm | 0.804 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 394.21 | mm | 1.58 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
