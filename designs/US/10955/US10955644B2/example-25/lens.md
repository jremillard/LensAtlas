# Zoom lens, 23 elements, 156.01 to 402.33 mm, f/4.78 to 5.31

- lens: US10955644B2/example-25
- source: US10955644B2
- example: Example 25, TABLE-US-00027 in text.md
- type: zoom lens
- elements: 23
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 156.01 to 402.33
- f_number: 4.78 to 5.31
- half_field_deg: 3.95 to 1.53
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom optical system, image pickup optical
system, and image pickup apparatus using the same". It has 23 elements with spherical surfaces only.
The focal length is 156.01 to 402.33 mm at f/4.78 to 5.31, with a half field of 3.95 to 1.53
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d10 | d22 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 156.01 | 4.78 | 3.95 | 5.65 | 74.5 | 18.59 | 8.82 |
| 2 | 246.27 | 5.13 | 2.5 | 42.72 | 37.43 | 15.25 | 12.16 |
| 3 | 402.33 | 5.31 | 1.53 | 79.25 | 0.9 | 2.6 | 24.82 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 155.309 | 9.9 | 1.48749 / 70.23 | element 1 |
| 2 | -1244.269 | 0.4 | air |  |
| 3 | 129.584 | 3 | 1.72047 / 34.71 | element 2 |
| 4 | 77.032 | 13.27 | 1.43875 / 94.66 | element 3 |
| 5 | 747.299 | d5 | air |  |
| 6 | -796.282 | 2.5 | 1.63854 / 55.38 | element 4 |
| 7 | 51.302 | 7.5 | 1.84666 / 23.78 | element 5 |
| 8 | 78.802 | 5.76 | air |  |
| 9 | -122.433 | 1.8 | 1.48749 / 70.23 | element 6 |
| 10 | -920.834 | d10 | air |  |
| 11 | 50.86 | 7.17 | 1.72047 / 34.71 | element 7 |
| 12 | 270.61 | 4.29 | air |  |
| 13 | 43.089 | 7.03 | 1.497 / 81.54 | element 8 |
| 14 | -1155.646 | 2 | 1.834 / 37.16 | element 9 |
| 15 | 39.393 | 20 | air |  |
| 16 | infinity | 6.64 | air | stop |
| 17 | 85.967 | 2 | 1.8081 / 22.76 | element 10 |
| 18 | 30.974 | 10.18 | 1.497 / 81.54 | element 11 |
| 19 | -41.778 | 3.5 | 1.7725 / 49.6 | element 12 |
| 20 | -115.653 | 5.09 | air |  |
| 21 | 45.463 | 4.81 | 1.8 / 29.84 | element 13 |
| 22 | 762.338 | d22 | air |  |
| 23 | -1571.184 | 1 | 1.6968 / 55.53 | element 14 |
| 24 | 22.426 | 2 | 1.85478 / 24.8 | element 15 |
| 25 | 29.042 | d25 | air |  |
| 26 | 84.585 | 1 | 1.6727 / 32.1 | element 16 |
| 27 | 41.679 | 3.79 | air |  |
| 28 | 41.64 | 4.22 | 1.51633 / 64.14 | element 17 |
| 29 | -51.115 | 3 | air |  |
| 30 | 68.66 | 3 | 1.85478 / 24.8 | element 18 |
| 31 | -148.561 | 1 | 1.618 / 63.4 | element 19 |
| 32 | 33.859 | 2.42 | air |  |
| 33 | -73.521 | 1 | 1.6968 / 55.53 | element 20 |
| 34 | 57.077 | 3 | air |  |
| 35 | 49.078 | 3.5 | 1.55032 / 75.5 | element 21 |
| 36 | 326.783 | 30 | air |  |
| 37 | 75.633 | 5 | 1.738 / 32.26 | element 22 |
| 38 | -29.494 | 1.5 | 1.8081 / 22.76 | element 23 |
| 39 | 532.928 | 28.77 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 156.01 | mm | 0.624 | printed | TABLE-US-00027 or the text next to it |
| f_2 | focal length | position 2 | 246.27 | mm | 0.985 | printed | TABLE-US-00027 or the text next to it |
| f_3 | focal length | position 3 | 402.33 | mm | 1.61 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
