# Zoom lens, 17 elements, 203 to 776 mm, f/6.42 to 9.18

- lens: US12742953B2/example-1
- source: US12742953B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 203 to 776
- f_number: 6.42 to 9.18
- half_field_deg: 6.08 to 1.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
17 elements with spherical surfaces only. The focal length is 203 to 776 mm at f/6.42 to 9.18, with
a half field of 6.08 to 1.6 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d19 | d22 | d26 | d29 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 203 | 6.42 | 6.08 | 39.49 | 43.89 | 46.32 | 21.38 | 26.74 | 37.98 |
| 2 | 390.84 | 7.3 | 3.17 | 98.84 | 32.37 | 45.47 | 12.89 | 23.95 | 61.62 |
| 3 | 776 | 9.18 | 1.6 | 129.47 | 3.29 | 47.31 | 3.01 | 26.42 | 96.27 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 208.14 | 8.3 | 1.48749 / 70.2 | element 1 |
| 2 | -575.227 | 39.2 | air |  |
| 3 | 117.4 | 11.35 | 1.497 / 81.5 | element 2 |
| 4 | -270.733 | 2.7 | 1.6134 / 44.3 | element 3 |
| 5 | 154.413 | d5 | air |  |
| 6 | -1313.396 | 3.5 | 1.80518 / 25.4 | element 4 |
| 7 | -65.332 | 1.4 | 1.7725 / 49.6 | element 5 |
| 8 | 114.681 | 2.08 | air |  |
| 9 | -137.293 | 1.4 | 1.83481 / 42.7 | element 6 |
| 10 | 893.658 | d10 | air |  |
| 11 | 48.839 | 8.05 | 1.497 / 81.5 | element 7 |
| 12 | -79.168 | 0.55 | air |  |
| 13 | 301.466 | 1.35 | 1.7725 / 49.6 | element 8 |
| 14 | 27.972 | 5.77 | 1.54072 / 47.2 | element 9 |
| 15 | 776.993 | 0.48 | air |  |
| 16 | 93.677 | 6.14 | 1.51823 / 58.9 | element 10 |
| 17 | -33.663 | 1.3 | 1.7725 / 49.6 | element 11 |
| 18 | -558.826 | 6.04 | air |  |
| 19 | infinity | d19 | air | stop |
| 20 | 71.179 | 1.3 | 2.00069 / 25.5 | element 12 |
| 21 | 35.239 | 4.65 | 1.6134 / 44.3 | element 13 |
| 22 | -67.501 | d22 | air |  |
| 23 | 112.661 | 2.56 | 1.51742 / 52.4 | element 14 |
| 24 | -88.341 | 1.22 | air |  |
| 25 | -100.206 | 0.9 | 1.59522 / 67.7 | element 15 |
| 26 | 29.728 | d26 | air |  |
| 27 | -43.8 | 1.3 | 1.497 / 81.5 | element 16 |
| 28 | 43.8 | 4.3 | 1.72047 / 34.7 | element 17 |
| 29 | -576.993 | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 203 | mm | 0.812 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.98 | mm | 0.152 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 6.08 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 390.84 | mm | 1.56 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 61.62 | mm | 0.246 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 3.17 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 776 | mm | 3.1 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 96.27 | mm | 0.388 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.6 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 22.1826): the printed height is that without distortion.
