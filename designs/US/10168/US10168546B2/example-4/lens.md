# Zoom lens, 24 elements, 8.5 to 153 mm, f/1.9 to 2.69

- lens: US10168546B2/example-4
- source: US10168546B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 24
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.5 to 153
- f_number: 1.9 to 2.69
- half_field_deg: 32.91 to 2.06
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including same". It has 24 elements with spherical surfaces only. The focal length is 8.5 to 153 mm
at f/1.9 to 2.69, with a half field of 32.91 to 2.06 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 30.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d15 | d22 | d25 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 8.5 | 1.9 | 32.91 | 1.61 | 42.34 | 9.89 | 20.9 |
| 2 | 32.2 | 1.9 | 9.69 | 33.31 | 6.39 | 15.49 | 19.56 |
| 3 | 153 | 2.69 | 2.06 | 49.42 | 7.22 | 3.15 | 14.96 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -168.583 | 3.12 | 1.834 / 37.2 | element 1 |
| 2 | 213.332 | 12.15 | air |  |
| 3 | 410.271 | 2.6 | 1.7495 / 35.3 | element 2 |
| 4 | 145.125 | 12.81 | 1.43875 / 94.9 | element 3 |
| 5 | -226.072 | 0.15 | air |  |
| 6 | 2011.936 | 11.15 | 1.43387 / 95.1 | element 4 |
| 7 | -107.601 | 11.82 | air |  |
| 8 | 249.853 | 9.83 | 1.43387 / 95.1 | element 5 |
| 9 | -149.851 | 2.41 | air |  |
| 10 | -100.905 | 2.37 | 1.7495 / 35.3 | element 6 |
| 11 | -146.816 | 0.15 | air |  |
| 12 | 138.167 | 10.38 | 1.59522 / 67.7 | element 7 |
| 13 | -198.196 | 2 | air |  |
| 14 | 48.85 | 5.25 | 1.741 / 52.6 | element 8 |
| 15 | 67.517 | d15 | air |  |
| 16 | 78.618 | 1 | 1.883 / 40.8 | element 9 |
| 17 | 15.191 | 5.28 | air |  |
| 18 | -48.678 | 6.22 | 1.80809 / 22.8 | element 10 |
| 19 | -12.679 | 0.75 | 1.883 / 40.8 | element 11 |
| 20 | 81.208 | 0.18 | air |  |
| 21 | 29.871 | 3.18 | 1.6668 / 33 | element 12 |
| 22 | 79.591 | d22 | air |  |
| 23 | -29.087 | 0.75 | 1.757 / 47.8 | element 13 |
| 24 | 40.552 | 2.71 | 1.84649 / 23.9 | element 14 |
| 25 | 7232.29 | d25 | air |  |
| 26 | -199.696 | 3.21 | 1.64 / 60.1 | element 15 |
| 27 | -41.168 | 0.15 | air |  |
| 28 | 83.319 | 3.61 | 1.51633 / 64.1 | element 16 |
| 29 | -112.016 | d29 | air |  |
| 30 | infinity | 0.15 | air | stop |
| 31 | 68.727 | 7.77 | 1.51742 / 52.4 | element 17 |
| 32 | -31.638 | 1 | 1.834 / 37.2 | element 18 |
| 33 | -164.778 | 33.2 | air |  |
| 34 | 74.176 | 5.53 | 1.51633 / 64.1 | element 19 |
| 35 | -48.389 | 1.68 | air |  |
| 36 | -143.574 | 1 | 1.7725 / 49.6 | element 20 |
| 37 | 22.16 | 9.76 | 1.50127 / 56.5 | element 21 |
| 38 | -48.141 | 0.14 | air |  |
| 39 | 79.676 | 6.67 | 1.48749 / 70.2 | element 22 |
| 40 | -27.732 | 1 | 1.883 / 40.8 | element 23 |
| 41 | 131.646 | 0.13 | air |  |
| 42 | 37.163 | 7.05 | 1.48749 / 70.2 | element 24 |
| 43 | -44.941 | 4.5 | air |  |
| 44 | infinity | 33 | 1.60859 / 46.4 |  |
| 45 | infinity | 13.2 | 1.51633 / 64.1 |  |
| 46 | infinity | 6.92 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.5 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 6.92 | mm | 0.0277 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 32.91 deg, position 1 | 5.5 | mm | 0.11 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 32.2 | mm | 0.129 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 6.92 | mm | 0.0277 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 9.69 deg, position 2 | 5.5 | mm | 0.11 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 153 | mm | 0.612 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 6.92 | mm | 0.0765 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.06 deg, position 3 | 5.5 | mm | 0.11 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 5.04526), `ih_2` (calculated 5.7176), `ih_3` (calculated
  5.64051): the printed height is that without distortion.
