# Zoom lens, 22 elements, 72.08 to 291.3 mm, f/4.6 to 5.8

- lens: US11287620B2/table-1
- source: US11287620B2
- example: Table 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 22
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.08 to 291.3
- f_number: 4.6 to 5.8
- half_field_deg: 16.7 to 4.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by RICOH COMPANY, LTD. from the patent "Zoom lens system, lens barrel, and imaging
device". It has 22 elements with spherical surfaces only. The focal length is 72.08 to 291.3 mm at
f/4.6 to 5.8, with a half field of 16.7 to 4.2 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d17 | d23 | d33 | d40 | d42 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 72.08 | 4.6 | 16.7 | 2.95 | 21.941 | 4.659 | 25.146 | 38.453 | 0.998465 |
| 2 | 135 | 5.1 | 8.9 | 29.38 | 13.751 | 12.849 | 16.957 | 46.644 | 0.995811 |
| 3 | 291.3 | 5.8 | 4.2 | 49.564 | 2 | 24.598 | 5.208 | 58.394 | 1.002073 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 109.489 | 4.05 | 1.48749 / 70.2 | element 1 |
| 2 | 1346.163 | 0.2 | air |  |
| 3 | 84.45 | 1.95 | 1.738 / 32.3 | element 2 |
| 4 | 49.769 | 9.02 | 1.497 / 81.6 | element 3 |
| 5 | 1342.515 | d5 | air |  |
| 6 | 124.201 | 4 | 1.6516 / 58.5 | element 4 |
| 7 | -186.275 | 1.34 | 1.53775 / 74.7 | element 5 |
| 8 | 362.228 | 3 | air |  |
| 9 | -257.022 | 1 | 1.6516 / 58.5 | element 6 |
| 10 | 22.616 | 1.4 | air |  |
| 11 | 22.808 | 2.6 | 1.80518 / 25.4 | element 7 |
| 12 | 37.531 | 16.46 | air |  |
| 13 | -154.978 | 1 | 1.95375 / 32.3 | element 8 |
| 14 | 96.03 | 2 | air |  |
| 15 | -95.527 | 1.2 | 1.804 / 46.5 | element 9 |
| 16 | 37.706 | 2.4 | 1.8081 / 22.8 | element 10 |
| 17 | 251.929 | d17 | air |  |
| 18 | infinity | 2 | air | stop |
| 19 | 62.42 | 3.93 | 1.804 / 46.5 | element 11 |
| 20 | -78.827 | 0.2 | air |  |
| 21 | 45.402 | 5.26 | 1.59522 / 67.7 | element 12 |
| 22 | -41.935 | 1.2 | 2.00069 / 25.5 | element 13 |
| 23 | -321.928 | d23 | air |  |
| 24 | -93.217 | 1 | 1.90366 / 31.3 | element 14 |
| 25 | 99.821 | 1.28 | air |  |
| 26 | 66.813 | 3.04 | 1.5941 / 60.5 | element 15 |
| 27 | -177.06 | 0.2 | air |  |
| 28 | 58.506 | 3 | 1.804 / 46.5 | element 16 |
| 29 | -271.111 | 2 | air |  |
| 30 | -315.044 | 1.8 | 1.80518 / 25.4 | element 17 |
| 31 | -48.174 | 1.2 | air |  |
| 32 | -45.134 | 0.95 | 1.7725 / 49.6 | element 18 |
| 33 | 45.832 | d33 | air |  |
| 34 | 92.685 | 6.56 | 1.60342 / 38 | element 19 |
| 35 | -22.387 | 1.2 | 1.91082 / 35.2 | element 20 |
| 36 | -58.706 | 6.561 | air |  |
| 37 | -26.52 | 1.15 | 1.83481 / 42.7 | element 21 |
| 38 | -100.411 | 0.2 | air |  |
| 39 | 346.562 | 3.9 | 1.64769 / 33.8 | element 22 |
| 40 | -52.47 | d40 | air |  |
| 41 | infinity | 1.5 | 1.51633 / 64.1 |  |
| 42 | infinity | d42 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.08 | mm | 0.288 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 40.44 | mm | 0.162 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 16.7 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 135 | mm | 0.54 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 48.63 | mm | 0.195 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 8.9 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 291.3 | mm | 1.17 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 60.38 | mm | 0.242 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.2 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
