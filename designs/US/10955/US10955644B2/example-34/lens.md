# Zoom lens, 22 elements, 151.14 to 387.19 mm, f/4.53

- lens: US10955644B2/example-34
- source: US10955644B2
- example: Example 34, TABLE-US-00036 in text.md
- type: zoom lens
- elements: 22
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 151.14 to 387.19
- f_number: 4.53
- half_field_deg: 4.07 to 1.58
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom optical system, image pickup optical
system, and image pickup apparatus using the same". It has 22 elements with spherical surfaces only.
The focal length is 151.14 to 387.19 mm at f/4.53, with a half field of 4.07 to 1.58 degrees. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d10 | d17 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 151.14 | 4.53 | 4.065 | 32.62 | 56.99 | 4.82 | 8.02 | 8.55 |
| 2 | 241.95 | 4.53 | 2.535 | 49.15 | 30.71 | 10.22 | 5.84 | 15.07 |
| 3 | 387.19 | 4.53 | 1.58 | 57.3 | 2.5 | 20.61 | 1.8 | 28.79 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 132.926 | 10 | 1.48749 / 70.23 | element 1 |
| 2 | -1700.958 | 9.25 | air |  |
| 3 | 107.749 | 3 | 1.65412 / 39.68 | element 2 |
| 4 | 62.991 | 13.2 | 1.43875 / 94.66 | element 3 |
| 5 | 372.262 | d5 | air |  |
| 6 | 405.033 | 1.8 | 1.497 / 81.54 | element 4 |
| 7 | 34.236 | 4.46 | 1.84666 / 23.78 | element 5 |
| 8 | 45.364 | 13.49 | air |  |
| 9 | -72.34 | 1.55 | 1.6779 / 50.72 | element 6 |
| 10 | 267.419 | d10 | air |  |
| 11 | 144.312 | 5.7 | 1.497 / 81.54 | element 7 |
| 12 | -124.886 | 0.3 | air |  |
| 13 | 45.444 | 6.7 | 1.497 / 81.54 | element 8 |
| 14 | 193.417 | 2.07 | air |  |
| 15 | 65.194 | 1.5 | 1.91082 / 35.25 | element 9 |
| 16 | 30.222 | 9.3 | 1.497 / 81.54 | element 10 |
| 17 | 116791.487 | d17 | air |  |
| 18 | infinity | 1 | air | stop |
| 19 | 64.834 | 5.5 | 1.58267 / 46.42 | element 11 |
| 20 | -67.122 | 1.1 | 1.883 / 40.76 | element 12 |
| 21 | -430.717 | d21 | air |  |
| 22 | -1131.367 | 1 | 1.717 / 47.92 | element 13 |
| 23 | 54.918 | d23 | air |  |
| 24 | 33.18 | 2 | 1.48749 / 70.23 | element 14 |
| 25 | 32.76 | 8.24 | air |  |
| 26 | -67.263 | 1.9 | 1.85478 / 24.8 | element 15 |
| 27 | -32.526 | 0.8 | 1.48749 / 70.23 | element 16 |
| 28 | 43.088 | 2.1 | air |  |
| 29 | -49.165 | 0.8 | 1.5725 / 57.74 | element 17 |
| 30 | 198.026 | 12.71 | air |  |
| 31 | 86.35 | 4.2 | 1.53172 / 48.84 | element 18 |
| 32 | -43.735 | 0.3 | air |  |
| 33 | 134.401 | 4 | 1.58144 / 40.75 | element 19 |
| 34 | -39.696 | 1 | 2.001 / 29.13 | element 20 |
| 35 | -103.563 | 39.56 | air |  |
| 36 | 53.236 | 5.51 | 1.6398 / 34.46 | element 21 |
| 37 | -55.124 | 1.2 | 2.001 / 29.13 | element 22 |
| 38 | 160.867 | 27.74 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 151.14 | mm | 0.605 | printed | TABLE-US-00036 or the text next to it |
| f_2 | focal length | position 2 | 241.95 | mm | 0.968 | printed | TABLE-US-00036 or the text next to it |
| f_3 | focal length | position 3 | 387.19 | mm | 1.55 | printed | TABLE-US-00036 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
