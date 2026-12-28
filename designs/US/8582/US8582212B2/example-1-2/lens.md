# Zoom lens, 13 elements, 40.8 to 147.004 mm, f/4.08 to 5.91

- lens: US8582212B2/example-1-2
- source: US8582212B2
- example: Example 1-2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 40.8 to 147.004
- f_number: 4.08 to 5.91
- half_field_deg: 15.39 to 4.17
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens, and imaging apparatus incorporating
the same". It has 13 elements with spherical surfaces only. The focal length is 40.8 to 147.004 mm
at f/4.08 to 5.91, with a half field of 15.39 to 4.17 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d8 | d20 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 40.8 | 4.08 | 15.395 | 1.2 | 15.853 | 9.224 | 19.513 |
| 2 | 77.523 | 4.56 | 7.915 | 33.64 | 6.439 | 9.389 | 25.195 |
| 3 | 147.004 | 5.91 | 4.165 | 54.683 | 2.1 | 2.516 | 45.993 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 88.502 | 5.1 | 1.51633 / 64.14 | element 1 |
| 2 | -69.916 | 2.1 | 1.80518 / 25.42 | element 2 |
| 3 | -130.441 | d3 | air |  |
| 4 | 89.512 | 1.5 | 1.72916 / 54.68 | element 3 |
| 5 | 15.466 | 2.65 | 1.8081 / 22.76 | element 4 |
| 6 | 30.504 | 2.01 | air |  |
| 7 | -30.352 | 1.02 | 1.7725 / 49.6 | element 5 |
| 8 | -327.681 | d8 | air |  |
| 9 | infinity | 1 | air | stop |
| 10 | 34.76 | 2.468 | 1.497 / 81.54 | element 6 |
| 11 | -83.968 | 0.2 | air |  |
| 12 | 23.409 | 3.514 | 1.48749 / 70.23 | element 7 |
| 13 | -38.261 | 1.15 | 1.90366 / 31.32 | element 8 |
| 14 | 197.372 | 12.654 | air |  |
| 15 | -94.069 | 0.98 | 1.72342 / 37.95 | element 9 |
| 16 | 24.369 | 1.644 | air |  |
| 17 | 61.32 | 2.598 | 1.60311 / 60.64 | element 10 |
| 18 | -39.599 | 0.2 | air |  |
| 19 | 26.2 | 2.689 | 1.7725 / 49.6 | element 11 |
| 20 | -284.03 | d20 | air |  |
| 21 | -40.239 | 1.68 | 1.6727 / 32.1 | element 12 |
| 22 | -24.829 | 5 | air |  |
| 23 | -22.056 | 1 | 1.741 / 52.64 | element 13 |
| 24 | 153.489 | d24 | air |  |
| 25 | infinity | 4 | 1.51633 / 64.14 |  |
| 26 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 40.8 | mm | 0.163 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 22.951 | mm | 0.0918 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 15.395 deg, position 1 | 10.82 | mm | 0.216 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 77.523 | mm | 0.31 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 28.633 | mm | 0.115 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 147.004 | mm | 0.588 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 49.431 | mm | 0.198 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
