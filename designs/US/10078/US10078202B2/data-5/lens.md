# Zoom lens, 18 elements, 72.1 to 193.96 mm, f/4.58 to 5.86

- lens: US10078202B2/data-5
- source: US10078202B2
- example: Numerical Data 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.1 to 193.96
- f_number: 4.58 to 5.86
- half_field_deg: 16.7 to 6.36
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 18 elements with spherical surfaces only. The focal length is 72.1 to
193.96 mm at f/4.58 to 5.86, with a half field of 16.7 to 6.36 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d8 | d14 | d17 | d24 | d32 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 72.1 | 4.58 | 16.7 | 2 | 29.24 | 2.41 | 11.59 | 4.7 | 46.09 |
| 2 | 129.94 | 5.51 | 9.45 | 15.23 | 11.55 | 9.49 | 6.36 | 2.88 | 63.74 |
| 3 | 193.96 | 5.86 | 6.36 | 26.28 | 1.2 | 16.46 | 2 | 1.03 | 73.33 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 66.176 | 1.25 | 1.8 / 29.8 | element 1 |
| 2 | 40.055 | 6 | 1.59522 / 67.7 | element 2 |
| 3 | -778.361 | d3 | air |  |
| 4 | 67.768 | 1.05 | 1.7725 / 49.6 | element 3 |
| 5 | 30.919 | 4.16 | air |  |
| 6 | -71.75 | 1.05 | 1.58913 / 61.1 | element 4 |
| 7 | 34.394 | 4.89 | 1.80518 / 25.4 | element 5 |
| 8 | 147.698 | d8 | air |  |
| 9 | 58.6 | 3.55 | 1.60311 / 60.6 | element 6 |
| 10 | -295.263 | 0.15 | air |  |
| 11 | 40.085 | 5.47 | 1.48749 / 70.2 | element 7 |
| 12 | -54.974 | 1.05 | 1.90366 / 31.3 | element 8 |
| 13 | -269.455 | 0.71 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | -45.707 | 0.9 | 1.66998 / 39.3 | element 9 |
| 16 | 21.6 | 6.01 | 1.8 / 29.8 | element 10 |
| 17 | 83.097 | d17 | air |  |
| 18 | -404.679 | 3.52 | 1.804 / 46.6 | element 11 |
| 19 | -38.78 | 0.15 | air |  |
| 20 | 86.512 | 7.85 | 1.60311 / 60.6 | element 12 |
| 21 | -23.22 | 0.95 | 1.90366 / 31.3 | element 13 |
| 22 | -171.263 | 0.15 | air |  |
| 23 | 45.851 | 2.66 | 1.7725 / 49.6 | element 14 |
| 24 | 943.105 | d24 | air |  |
| 25 | 214.108 | 0.95 | 1.883 / 40.8 | element 15 |
| 26 | 30.18 | 2.76 | air |  |
| 27 | -46.195 | 5.09 | 1.84666 / 23.9 | element 16 |
| 28 | -27.28 | 7.99 | air |  |
| 29 | -24.126 | 1.05 | 1.70154 / 41.2 | element 17 |
| 30 | -156.084 | 0.15 | air |  |
| 31 | 50.204 | 2.27 | 1.84666 / 23.9 | element 18 |
| 32 | 98.403 | d32 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.1 | mm | 0.288 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 16.7 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 129.94 | mm | 0.52 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 9.45 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 193.96 | mm | 0.776 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 6.36 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
