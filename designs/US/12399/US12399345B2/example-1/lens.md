# Zoom lens, 21 elements, 103 to 294 mm, f/2.91

- lens: US12399345B2/example-1
- source: US12399345B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 103 to 294
- f_number: 2.91
- half_field_deg: 11.86 to 4.21
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens, extender, and image pickup
apparatus". It has 21 elements with spherical surfaces only. The focal length is 103 to 294 mm at
f/2.91, with a half field of 11.86 to 4.21 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 23.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d14 | d32 | d35 |
|---|---|---|---|---|---|---|---|
| 1 | 103 | 2.91 | 11.86 | 2.5 | 93.24 | 2.46 | 72.56 |
| 2 | 192.2 | 2.91 | 6.42 | 59.47 | 36.27 | 6.3 | 68.73 |
| 3 | 294 | 2.91 | 4.21 | 94.39 | 1.35 | 2 | 73.03 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 348.214 | 4 | 1.673 / 38.3 | element 1 |
| 2 | 155.532 | 14.01 | 1.43875 / 94.7 | element 2 |
| 3 | -713.399 | 0.3 | air |  |
| 4 | 159.388 | 11 | 1.43875 / 94.7 | element 3 |
| 5 | 6056.224 | d5 | air |  |
| 6 | 85.693 | 9.59 | 1.65412 / 39.7 | element 4 |
| 7 | -482.32 | 0.3 | air |  |
| 8 | 1229.057 | 1.8 | 1.60342 / 38 | element 5 |
| 9 | 47.388 | 10 | air |  |
| 10 | -280.812 | 1.8 | 1.497 / 81.5 | element 6 |
| 11 | 51.38 | 7.13 | 1.91082 / 35.3 | element 7 |
| 12 | 194.966 | 5.57 | air |  |
| 13 | -82.611 | 1.8 | 1.72916 / 54.7 | element 8 |
| 14 | 293.893 | d14 | air |  |
| 15 | 196.9 | 6.61 | 1.497 / 81.5 | element 9 |
| 16 | -114.138 | 0.3 | air |  |
| 17 | 93.409 | 4.07 | 1.497 / 81.5 | element 10 |
| 18 | 252.342 | 0.3 | air |  |
| 19 | 63.068 | 3.87 | 1.497 / 81.5 | element 11 |
| 20 | 103.727 | 6.11 | air |  |
| 21 | -93.47 | 2.2 | 1.48749 / 70.2 | element 12 |
| 22 | 71.054 | 5.98 | air |  |
| 23 | infinity | 12.58 | air | stop |
| 24 | 92.191 | 8.7 | 1.59522 / 67.7 | element 13 |
| 25 | -96.989 | 0.81 | air |  |
| 26 | -314.351 | 2 | 1.6134 / 44.3 | element 14 |
| 27 | 67.755 | 5 | air |  |
| 28 | 135.609 | 1.8 | 1.85478 / 24.8 | element 15 |
| 29 | 55.827 | 7.22 | 1.59282 / 68.6 | element 16 |
| 30 | -345.354 | 0.15 | air |  |
| 31 | 76.673 | 4.86 | 1.8707 / 40.7 | element 17 |
| 32 | 5031.14 | d32 | air |  |
| 33 | -10122.483 | 3.34 | 1.89286 / 20.4 | element 18 |
| 34 | -122.717 | 1.5 | 1.673 / 38.1 | element 19 |
| 35 | 59.654 | d35 | air |  |
| 36 | 67.735 | 8.22 | 1.6398 / 34.5 | element 20 |
| 37 | -127.121 | 3.04 | air |  |
| 38 | -141.175 | 2 | 2.001 / 29.1 | element 21 |
| 39 | 191.628 | 41.27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 103 | mm | 0.412 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 41.27 | mm | 0.165 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 11.86 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 192.2 | mm | 0.769 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 41.27 | mm | 0.165 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 6.42 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 294 | mm | 1.18 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 41.27 | mm | 0.165 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.21 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
