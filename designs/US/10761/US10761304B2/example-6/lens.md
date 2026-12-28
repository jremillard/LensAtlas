# Zoom lens, 16 elements, 72.1 to 292 mm, f/4.54 to 5.88

- lens: US10761304B2/example-6
- source: US10761304B2
- example: Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.1 to 292
- f_number: 4.54 to 5.88
- half_field_deg: 16.79 to 4.13
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by NIKON CORPORATION from the patent "Zoom optical system, optical apparatus and method
for manufacturing the zoom optical system". It has 16 elements with spherical surfaces only. The
focal length is 72.1 to 292 mm at f/4.54 to 5.88, with a half field of 16.79 to 4.13 degrees. The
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

| position | focal length | F-number | half field (deg) | d5 | d9 | d12 | d18 | d21 | d29 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 72.1 | 4.54 | 16.79 | 2 | 5.4 | 41.592 | 21.578 | 2 | 38.318557 |
| 2 | 100 | 4.72 | 11.95 | 26.835 | 5.1 | 32.879 | 20.267 | 3.311 | 41.008859 |
| 3 | 292 | 5.88 | 4.13 | 74.493 | 4.5 | 2 | 21.578 | 2.001 | 61.313485 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 508.9189 | 3.766 | 1.48749 / 70.31 | element 1 |
| 2 | -429.0392 | 0.2 | air |  |
| 3 | 100.5086 | 1.7 | 1.6727 / 32.19 | element 2 |
| 4 | 64.9622 | 8.695 | 1.497 / 81.73 | element 3 |
| 5 | 2159.2215 | d5 | air |  |
| 6 | 177.6966 | 1 | 1.83481 / 42.73 | element 4 |
| 7 | 35.6714 | 6.299 | air |  |
| 8 | 37.8917 | 2.779 | 1.84666 / 23.8 | element 5 |
| 9 | 62.3935 | d9 | air |  |
| 10 | -64.2559 | 1 | 1.67003 / 47.14 | element 6 |
| 11 | 36.7145 | 3.536 | 1.7552 / 27.57 | element 7 |
| 12 | 146.9123 | d12 | air |  |
| 13 | 109.384 | 3.81 | 1.8061 / 40.97 | element 8 |
| 14 | -70.8019 | 0.2 | air |  |
| 15 | 42.2948 | 5.265 | 1.497 / 81.73 | element 9 |
| 16 | -53.8261 | 1 | 1.85026 / 32.35 | element 10 |
| 17 | 161.9717 | 1.485 | air |  |
| 18 | infinity | d18 | air | stop |
| 19 | 106.0675 | 4.532 | 1.5168 / 63.88 | element 11 |
| 20 | -28.5067 | 1 | 1.801 / 34.92 | element 12 |
| 21 | -53.2383 | d21 | air |  |
| 22 | -126.6137 | 1 | 1.90366 / 31.27 | element 13 |
| 23 | 60.3618 | 10.455 | air |  |
| 24 | -323.447 | 4.054 | 1.68893 / 31.16 | element 14 |
| 25 | -33.141 | 16.327 | air |  |
| 26 | -24.374 | 1 | 1.7725 / 49.62 | element 15 |
| 27 | -200.9248 | 0.2 | air |  |
| 28 | 79.6785 | 3.126 | 1.71736 / 29.57 | element 16 |
| 29 | -428.7833 | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.1 | mm | 0.288 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.32 | mm | 0.153 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 16.79 deg, position 1 | 21.6 | mm | 0.432 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 100 | mm | 0.4 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 41.01 | mm | 0.164 | printed | TABLE-US-00006 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 11.95 deg, position 2 | 21.6 | mm | 0.432 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 292 | mm | 1.17 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 61.32 | mm | 0.245 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.13 deg, position 3 | 21.6 | mm | 0.432 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
