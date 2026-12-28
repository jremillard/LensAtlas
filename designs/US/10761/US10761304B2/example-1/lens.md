# Zoom lens, 16 elements, 72.1 to 292 mm, f/4.54 to 5.88

- lens: US10761304B2/example-1
- source: US10761304B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.1 to 292
- f_number: 4.54 to 5.88
- half_field_deg: 16.8 to 4.13
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by NIKON CORPORATION from the patent "Zoom optical system, optical apparatus and method
for manufacturing the zoom optical system". It has 16 elements with spherical surfaces only. The
focal length is 72.1 to 292 mm at f/4.54 to 5.88, with a half field of 16.8 to 4.13 degrees. The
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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d18 | d21 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 72.1 | 4.54 | 16.8 | 2 | 41.625 | 21.563 | 2 | 38.31004 |
| 2 | 99.9 | 4.73 | 11.96 | 26.394 | 32.81 | 20.201 | 3.362 | 41.110182 |
| 3 | 292 | 5.88 | 4.13 | 73.625 | 2 | 21.407 | 2.156 | 61.305488 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 443.9646 | 3.817 | 1.48749 / 70.31 | element 1 |
| 2 | -469.6963 | 0.2 | air |  |
| 3 | 100.9381 | 1.7 | 1.6727 / 32.19 | element 2 |
| 4 | 64.8256 | 8.767 | 1.497 / 81.73 | element 3 |
| 5 | 2578.1121 | d5 | air |  |
| 6 | 189.1236 | 1 | 1.7725 / 49.62 | element 4 |
| 7 | 35.4799 | 7.123 | air |  |
| 8 | 37.2041 | 2.691 | 1.80518 / 25.45 | element 5 |
| 9 | 57.9432 | 4.513 | air |  |
| 10 | -64.2854 | 1 | 1.67003 / 47.14 | element 6 |
| 11 | 37.2626 | 3.5 | 1.7552 / 27.57 | element 7 |
| 12 | 146.7584 | d12 | air |  |
| 13 | 107.2202 | 3.817 | 1.8061 / 40.97 | element 8 |
| 14 | -71.1994 | 0.2 | air |  |
| 15 | 41.9753 | 5.272 | 1.497 / 81.73 | element 9 |
| 16 | -54.1569 | 1 | 1.85026 / 32.35 | element 10 |
| 17 | 154.3187 | 1.508 | air |  |
| 18 | infinity | d18 | air | stop |
| 19 | 104.1819 | 4.528 | 1.5168 / 63.88 | element 11 |
| 20 | -28.6539 | 1 | 1.801 / 34.92 | element 12 |
| 21 | -53.7161 | d21 | air |  |
| 22 | -120.9949 | 1 | 1.90366 / 31.27 | element 13 |
| 23 | 61.5584 | 10.276 | air |  |
| 24 | -319.9239 | 4.049 | 1.68893 / 31.16 | element 14 |
| 25 | -33.0322 | 16.448 | air |  |
| 26 | -24.1471 | 1 | 1.7725 / 49.62 | element 15 |
| 27 | -213.338 | 0.2 | air |  |
| 28 | 79.7473 | 3.205 | 1.71736 / 29.57 | element 16 |
| 29 | -323.3417 | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.1 | mm | 0.288 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.31 | mm | 0.153 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 16.8 deg, position 1 | 21.6 | mm | 0.432 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 99.9 | mm | 0.4 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 41.11 | mm | 0.164 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 11.96 deg, position 2 | 21.6 | mm | 0.432 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 292 | mm | 1.17 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 61.31 | mm | 0.245 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.13 deg, position 3 | 21.6 | mm | 0.432 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
