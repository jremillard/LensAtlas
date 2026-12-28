# Zoom lens, 15 elements, 71.4 to 294 mm, f/4.56 to 5.89

- lens: US10678030B2/example-1
- source: US10678030B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 71.4 to 294
- f_number: 4.56 to 5.89
- half_field_deg: 11.41 to 2.73
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom optical system, optical apparatus and method
for manufacturing the zoom optical system". It has 15 elements with spherical surfaces only. The
focal length is 71.4 to 294 mm at f/4.56 to 5.89, with a half field of 11.41 to 2.73 degrees. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d26 |
|---|---|---|---|---|---|---|
| 1 | 71.4 | 4.56 | 11.41 | 2.881 | 29.543 | 45.318382 |
| 2 | 100 | 4.26 | 8.02 | 37.56 | 26.683 | 39.420535 |
| 3 | 294 | 5.89 | 2.73 | 65.654 | 2 | 70.081949 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 91.1552 | 6.167 | 1.5168 / 63.88 | element 1 |
| 2 | -844.6033 | 0.204 | air |  |
| 3 | 92.5357 | 1.5 | 1.64769 / 33.73 | element 2 |
| 4 | 45.6802 | 6.598 | 1.48749 / 70.31 | element 3 |
| 5 | 154.0927 | d5 | air |  |
| 6 | -211.4795 | 1 | 1.6968 / 55.52 | element 4 |
| 7 | 22.5821 | 3.677 | 1.80518 / 25.45 | element 5 |
| 8 | 60.3602 | 2.652 | air |  |
| 9 | -46.9021 | 1 | 1.7725 / 49.62 | element 6 |
| 10 | 299.7358 | d10 | air |  |
| 11 | 48.8916 | 3.796 | 1.6968 / 55.52 | element 7 |
| 12 | -131.4333 | 1 | air |  |
| 13 | infinity | 1 | air | stop |
| 14 | 39.8799 | 4.932 | 1.6968 / 55.52 | element 8 |
| 15 | -49.6069 | 1 | 1.85026 / 32.35 | element 9 |
| 16 | 72.3703 | 8.805 | air |  |
| 17 | 57.3477 | 1 | 1.801 / 34.92 | element 10 |
| 18 | 18.1075 | 6.038 | 1.48749 / 70.31 | element 11 |
| 19 | -116.1586 | 0.2 | air |  |
| 20 | 26.5494 | 3.513 | 1.62004 / 36.4 | element 12 |
| 21 | 96.5593 | 5.002 | air |  |
| 22 | -119.7021 | 3.51 | 1.7495 / 35.25 | element 13 |
| 23 | -16.6839 | 1 | 1.6968 / 55.52 | element 14 |
| 24 | 25.623 | 15.836 | air |  |
| 25 | 124.9308 | 2.143 | 1.48749 / 70.31 | element 15 |
| 26 | -480.8453 | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 71.4 | mm | 0.286 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 45.32 | mm | 0.181 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 11.41 deg, position 1 | 14.25 | mm | 0.285 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 100 | mm | 0.4 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 39.43 | mm | 0.158 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 8.02 deg, position 2 | 14.25 | mm | 0.285 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 294 | mm | 1.18 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 70.09 | mm | 0.28 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.73 deg, position 3 | 14.25 | mm | 0.285 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
