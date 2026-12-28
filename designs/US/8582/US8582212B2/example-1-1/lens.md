# Zoom lens, 13 elements, 40.804 to 147.015 mm, f/4.08 to 5.87

- lens: US8582212B2/example-1-1
- source: US8582212B2
- example: Example 1-1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 40.804 to 147.015
- f_number: 4.08 to 5.87
- half_field_deg: 15.21 to 4.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens, and imaging apparatus incorporating
the same". It has 13 elements with spherical surfaces only. The focal length is 40.804 to 147.015 mm
at f/4.08 to 5.87, with a half field of 15.21 to 4.15 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d21 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 40.804 | 4.08 | 15.205 | 0.8 | 19.251 | 10.473 | 19.38 |
| 2 | 77.526 | 4.45 | 7.845 | 36.336 | 5.3 | 10.957 | 23.228 |
| 3 | 147.015 | 5.87 | 4.15 | 60.036 | 1.022 | 2.294 | 46.555 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 87.805 | 5 | 1.51633 / 64.14 | element 1 |
| 2 | -87.805 | 2.1 | 1.78472 / 25.68 | element 2 |
| 3 | -178.563 | d3 | air |  |
| 4 | 107.059 | 1.13 | 1.72916 / 54.68 | element 3 |
| 5 | 18.723 | 1.247 | air |  |
| 6 | 19.754 | 2.205 | 1.84666 / 23.78 | element 4 |
| 7 | 40.83 | 1.481 | air |  |
| 8 | -47.239 | 1.02 | 1.788 / 47.37 | element 5 |
| 9 | 340.768 | d9 | air |  |
| 10 | infinity | 0.9 | air | stop |
| 11 | 36.669 | 2.276 | 1.497 / 81.54 | element 6 |
| 12 | -101.134 | 0.15 | air |  |
| 13 | 26.352 | 3.17 | 1.48749 / 70.23 | element 7 |
| 14 | -39.131 | 1.2 | 1.91082 / 35.25 | element 8 |
| 15 | 401.57 | 10.124 | air |  |
| 16 | -40.884 | 0.95 | 1.834 / 37.16 | element 9 |
| 17 | 33.793 | 1.277 | air |  |
| 18 | 63.406 | 2.973 | 1.60311 / 60.64 | element 10 |
| 19 | -25.058 | 0.15 | air |  |
| 20 | 35.694 | 2.29 | 1.7725 / 49.6 | element 11 |
| 21 | -128.815 | d21 | air |  |
| 22 | -37.415 | 1.7 | 1.5927 / 35.31 | element 12 |
| 23 | -22.381 | 4.7 | air |  |
| 24 | -19.39 | 1 | 1.60311 / 60.64 | element 13 |
| 25 | 86.781 | d25 | air |  |
| 26 | infinity | 4 | 1.51633 / 64.14 |  |
| 27 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 40.804 | mm | 0.163 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 22.819 | mm | 0.0913 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 15.205 deg, position 1 | 10.82 | mm | 0.216 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 77.526 | mm | 0.31 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 26.667 | mm | 0.107 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 147.015 | mm | 0.588 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 49.994 | mm | 0.2 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
