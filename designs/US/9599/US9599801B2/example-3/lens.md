# Zoom lens, 20 elements, 10 to 15 mm, f/2.49 to 3.19

- lens: US9599801B2/example-3
- source: US9599801B2
- example: Example 3, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 10 to 15
- f_number: 2.49 to 3.19
- half_field_deg: 46.8 to 35.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Projection zoom lens and projection type
display device". It has 20 elements with spherical surfaces only. The focal length is 10 to 15 mm at
f/2.49 to 3.19, with a half field of 46.8 to 35.3 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d19 | d22 | d24 | d26 | d34 |
|---|---|---|---|---|---|---|---|---|
| 1 | 10 | 2.49 | 46.8 | 27.475 | 0.467 | 49.683 | 3.736 | 11.309 |
| 2 | 11.5 | 2.68 | 42.8 | 18.461 | 2.527 | 45.429 | 11.297 | 14.956 |
| 3 | 13 | 2.88 | 39.3 | 12.076 | 3.754 | 40.376 | 18.404 | 18.06 |
| 4 | 15 | 3.19 | 35.3 | 5.609 | 6.27 | 31.5 | 26.866 | 22.425 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.534 | 13.264 | 1.6727 / 32.1 | element 1 |
| 2 | 109.506 | 0.281 | air |  |
| 3 | 39.823 | 2.428 | 1.881 / 40.14 | element 2 |
| 4 | 23.858 | 11.251 | air |  |
| 5 | 51.311 | 2.055 | 1.91082 / 35.25 | element 3 |
| 6 | 23.193 | 8.902 | air |  |
| 7 | infinity | 1.728 | 1.90366 / 31.31 | element 4 |
| 8 | 29.59 | 8.58 | air |  |
| 9 | 180.738 | 1.868 | 1.80518 / 25.42 | element 5 |
| 10 | 31.132 | 12.732 | 1.6134 / 44.27 | element 6 |
| 11 | -39.253 | 0.187 | air |  |
| 12 | 292.389 | 1.681 | 1.6968 / 55.53 | element 7 |
| 13 | 71.606 | 5.847 | air |  |
| 14 | -197.629 | 11.699 | 1.51742 / 52.43 | element 8 |
| 15 | -30.337 | 4.643 | air |  |
| 16 | -38.563 | 4.255 | 1.48749 / 70.24 | element 9 |
| 17 | -28.837 | 0.28 | air |  |
| 18 | -43.733 | 1.354 | 1.59282 / 68.62 | element 10 |
| 19 | 50.287 | d19 | air |  |
| 20 | 253.635 | 1.541 | 1.59282 / 68.62 | element 11 |
| 21 | 50.061 | 5.203 | 1.57501 / 41.5 | element 12 |
| 22 | -103.255 | d22 | air |  |
| 23 | 54.499 | 2.725 | 1.6727 / 32.1 | element 13 |
| 24 | 164.33 | d24 | air |  |
| 25 | 62.236 | 4.237 | 1.48749 / 70.24 | element 14 |
| 26 | -117.493 | d26 | air |  |
| 27 | -123.922 | 1.027 | 1.83481 / 42.72 | element 15 |
| 28 | 22.714 | 8.086 | 1.48749 / 70.24 | element 16 |
| 29 | -14.052 | 0.022 | air |  |
| 30 | -14.089 | 0.933 | 1.804 / 46.58 | element 17 |
| 31 | 63.24 | 4.534 | 1.48749 / 70.24 | element 18 |
| 32 | -29.381 | 1.193 | air |  |
| 33 | 184.669 | 9.726 | 1.497 / 81.61 | element 19 |
| 34 | -24.834 | d34 | air |  |
| 35 | 102.308 | 4.002 | 1.497 / 81.61 | element 20 |
| 36 | -89.83 | 10 | air |  |
| 37 | infinity | 36.5 | 1.51633 / 64.14 |  |
| 38 | infinity | 1 | 1.50847 / 61.19 |  |
| 39 | infinity | 7.486 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 42.2 | mm | 0.169 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 11.5 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 42.2 | mm | 0.169 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 13 | mm | 0.052 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 42.2 | mm | 0.169 | printed | TABLE-US-00005 or the text next to it |
| f_4 | focal length | position 4 | 15 | mm | 0.06 | printed | TABLE-US-00005 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 42.2 | mm | 0.169 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
