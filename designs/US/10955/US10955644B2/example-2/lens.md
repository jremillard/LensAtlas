# Zoom lens, 22 elements, 101.61 to 393.07 mm, f/4.58 to 5.78

- lens: US10955644B2/example-2
- source: US10955644B2
- example: Example 2, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 22
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 101.61 to 393.07
- f_number: 4.58 to 5.78
- half_field_deg: 6.11 to 1.57
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom optical system, image pickup optical
system, and image pickup apparatus using the same". It has 22 elements and 3 aspheric surfaces. The
focal length is 101.61 to 393.07 mm at f/4.58 to 5.78, with a half field of 6.11 to 1.57 degrees.
The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d19 | d22 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 101.61 | 4.58 | 6.105 | 27.7 | 67.83 | 8.09 | 16.6 | 3.83 |
| 2 | 200.18 | 5.15 | 3.095 | 62.3 | 33.24 | 9.86 | 11.48 | 7.17 |
| 3 | 393.07 | 5.78 | 1.575 | 93.09 | 2.44 | 1.89 | 20.71 | 5.92 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 111.721 | 8.52 | 1.48749 / 70.23 | element 1 |
| 2 | 2761.774 | 0.2 | air |  |
| 3 | 109.671 | 2.74 | 1.65412 / 39.68 | element 2 |
| 4 | 58.341 | 12.39 | 1.43875 / 94.66 | element 3 |
| 5 | 532.867 | d5 | air |  |
| 6 | -1399.873 | 2.64 | 1.85478 / 24.8 | element 4 |
| 7 | -80.384 | 1.6 | 1.48749 / 70.23 | element 5 |
| 8 | 37.086 | 2.51 | 1.8061 / 33.27 | element 6 |
| 9 | 50.402 | 3.5 | air |  |
| 10 | -77.132 | 1.5 | 1.83481 / 42.71 | element 7 |
| 11 | 111.28 | d11 | air |  |
| 12 | infinity | 1.8 | air | stop |
| 13 | 37.402 | 6.39 | 1.497 / 81.54 | element 8, asphere |
| 14 | -219.288 | 2.33 | air | asphere |
| 15 | 127.887 | 1.5 | 1.76182 / 26.52 | element 9 |
| 16 | 45.105 | 5.35 | 1.497 / 81.54 | element 10 |
| 17 | -122.323 | 0.32 | air |  |
| 18 | 116.003 | 3.93 | 1.497 / 81.54 | element 11 |
| 19 | -58.952 | d19 | air |  |
| 20 | -884.227 | 2.18 | 1.92286 / 18.9 | element 12 |
| 21 | -88.666 | 1.3 | 1.7432 / 49.29 | element 13 |
| 22 | 33.44 | d22 | air | asphere |
| 23 | 56.69 | 1.4 | 1.8042 / 46.5 | element 14 |
| 24 | 27.944 | d24 | air |  |
| 25 | 134.078 | 3.28 | 1.43875 / 94.66 | element 15 |
| 26 | -33.18 | 9.94 | air |  |
| 27 | 120.362 | 2.45 | 1.92286 / 20.88 | element 16 |
| 28 | -122.423 | 0.9 | 1.59282 / 68.63 | element 17 |
| 29 | 20.413 | 7.55 | air |  |
| 30 | -28.974 | 0.9 | 1.7725 / 49.6 | element 18 |
| 31 | -245.135 | 1.94 | air |  |
| 32 | 48.912 | 4.86 | 1.6398 / 34.46 | element 19 |
| 33 | -31.932 | 1.3 | 1.92286 / 20.88 | element 20 |
| 34 | -94.105 | 0.3 | air |  |
| 35 | 141.087 | 5.54 | 1.59551 / 39.24 | element 21 |
| 36 | -23.829 | 1.3 | 1.92286 / 20.88 | element 22 |
| 37 | -33.58 | 28.25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | 0 | -2.08583E-06 | 4.45329E-09 | 1.53138E-12 |
| 14 | 0 | 6.40441E-06 | 5.28792E-09 | 2.00163E-12 |
| 22 | -1.014 | 3.75206E-06 | -8.15545E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 101.61 | mm | 0.406 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 200.18 | mm | 0.801 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 393.07 | mm | 1.57 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
