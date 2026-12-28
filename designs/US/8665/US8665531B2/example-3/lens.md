# Zoom lens, 18 elements, 104.16 to 259.76 mm, f/4.6 to 5.8

- lens: US8665531B2/example-3
- source: US8665531B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 104.16 to 259.76
- f_number: 4.6 to 5.8
- half_field_deg: 11.73 to 4.76
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 18 elements with spherical
surfaces only. The focal length is 104.16 to 259.76 mm at f/4.6 to 5.8, with a half field of 11.73
to 4.76 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d12 | d19 | d21 | d29 | d34 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 104.16 | 4.6 | 11.73 | 7.47 | 28.17 | 3.73 | 23.06 | 21.31 | 70.65 |
| 2 | 166.66 | 5.2 | 7.4 | 38.3 | 21.94 | 8.19 | 12.45 | 16.65 | 87.69 |
| 3 | 391 | 5.8 | 3.17 | 86.68 | 10.09 | 8.35 | 14.14 | 0.99 | 113.37 |
| 4 | 125.47 | 5.2 | 9.78 | 19.4 | 25.27 | 6.22 | 18.32 | 19.76 | 77.35 |
| 5 | 259.76 | 5.8 | 4.76 | 65.42 | 16.65 | 9.25 | 7.53 | 10.05 | 103.45 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 152.443 | 5.1 | 1.48749 / 70.2 | element 1 |
| 3 | 453.52 | 0.15 | air |  |
| 4 | 92.654 | 3.5 | 1.92286 / 18.9 | element 2 |
| 5 | 68.395 | 1 | 1.76498 / 15 | element 3 |
| 6 | 74.634 | 10.7 | 1.497 / 81.6 | element 4 |
| 7 | 1331.363 | d7 | air |  |
| 8 | 887.378 | 1.4 | 1.72916 / 54.7 | element 5 |
| 9 | 58.475 | 3.3 | air |  |
| 10 | -53.395 | 1.4 | 1.6228 / 57.1 | element 6 |
| 11 | 75.053 | 2.7 | 1.84666 / 23.8 | element 7 |
| 12 | -1214.849 | d12 | air |  |
| 13 | -342.979 | 4.8 | 1.43875 / 95 | element 8 |
| 14 | -33.968 | 1.2 | air |  |
| 15 | -34.975 | 2 | 1.6968 / 55.5 | element 9 |
| 16 | -61.633 | 0.2 | air |  |
| 17 | 64.436 | 3 | 1.62299 / 58.1 | element 10 |
| 18 | 841.03 | 2.5 | air |  |
| 19 | infinity | d19 | air | stop |
| 20 | -42.941 | 2.9 | 1.60311 / 60.7 | element 11 |
| 21 | -60.148 | d21 | air |  |
| 22 | -573.63 | 3.3 | 1.48749 / 70.2 | element 12 |
| 23 | -59.065 | 0.15 | air |  |
| 24 | 439.883 | 1.5 | 1.80518 / 25.4 | element 13 |
| 25 | 46.846 | 1.3 | air |  |
| 26 | 89.48 | 3.3 | 1.48749 / 70.2 | element 14 |
| 27 | -137.45 | 0.15 | air |  |
| 28 | 42.901 | 4 | 1.66672 / 48.3 | element 15 |
| 29 | -970.564 | d29 | air |  |
| 30 | -824.208 | 1.45 | 1.8061 / 41 | element 16 |
| 31 | 32.805 | 0.33 | air |  |
| 32 | 32.322 | 4.3 | 1.72825 / 28.5 | element 17 |
| 33 | -124.055 | 1.45 | 1.7725 / 49.6 | element 18 |
| 34 | 51.881 | d34 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 104.16 | mm | 0.417 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 70.65 | mm | 0.283 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 11.73 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 166.66 | mm | 0.667 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 87.69 | mm | 0.351 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 7.4 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 391 | mm | 1.56 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 113.37 | mm | 0.453 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.17 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |
| f_4 | focal length | position 4 | 125.47 | mm | 0.502 | printed | TABLE-US-00003 or the text next to it |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 77.35 | mm | 0.309 | printed | TABLE-US-00003 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 9.78 deg, position 4 | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |
| f_5 | focal length | position 5 | 259.76 | mm | 1.04 | printed | TABLE-US-00003 or the text next to it |
| bf_5 | paraxial focus from the last surface of the table | position 5 | 103.45 | mm | 0.414 | printed | TABLE-US-00003 or the text next to it |
| ih_5 | image height of the chief ray, magnitude | 4.76 deg, position 5 | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
