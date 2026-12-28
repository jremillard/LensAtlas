# Zoom lens, 13 elements, 56.85 to 242.93 mm, f/4.5 to 7.1

- lens: US12259534B2/example-4
- source: US12259534B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 56.85 to 242.93
- f_number: 4.5 to 7.1
- half_field_deg: 13.51 to 3.22
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and optical apparatus". It has 13
elements with spherical surfaces only. The focal length is 56.85 to 242.93 mm at f/4.5 to 7.1, with
a half field of 13.51 to 3.22 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d8 | d11 | d14 | d19 | d23 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 56.85 | 4.5 | 13.51 | 2.12 | 23.94 | 2.63 | 10.39 | 25.27 | 21.47 |
| 2 | 153.09 | 6.8 | 5.1 | 54.79 | 16.78 | 8.76 | 4.26 | 11.2 | 42.7 |
| 3 | 242.93 | 7.1 | 3.22 | 67.15 | 1.93 | 11.13 | 1.89 | 1.92 | 66.84 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.487 | 1.7 | 1.95375 / 32.3 | element 1 |
| 2 | 46.145 | 5.5 | 1.497 / 81.5 | element 2 |
| 3 | -412.764 | d3 | air |  |
| 4 | -291.337 | 1 | 1.51742 / 52.4 | element 3 |
| 5 | 20.318 | 5.63 | 1.673 / 38.3 | element 4 |
| 6 | -59.893 | 0.74 | air |  |
| 7 | -52.272 | 1 | 1.7725 / 49.6 | element 5 |
| 8 | 44.08 | d8 | air |  |
| 9 | 29.952 | 3.28 | 1.497 / 81.5 | element 6 |
| 10 | -171.152 | 0.5 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | -28.71 | 0.8 | 1.703 / 52.4 | element 7 |
| 13 | 34.075 | 2 | 1.673 / 38.3 | element 8 |
| 14 | 134.433 | d14 | air |  |
| 15 | 141.263 | 1.2 | 2.0509 / 26.9 | element 9 |
| 16 | 39.129 | 4.11 | 1.497 / 81.5 | element 10 |
| 17 | -28.244 | 0.33 | air |  |
| 18 | 44.211 | 3.21 | 1.65844 / 50.9 | element 11 |
| 19 | -78.835 | d19 | air |  |
| 20 | -143.738 | 2.45 | 1.7888 / 28.4 | element 12 |
| 21 | -35.836 | 3.43 | air |  |
| 22 | -28.098 | 1 | 1.755 / 52.3 | element 13 |
| 23 | 44.815 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 56.85 | mm | 0.227 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 13.51 deg, position 1 | 13.66 | mm | 0.273 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 153.09 | mm | 0.612 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 5.1 deg, position 2 | 13.66 | mm | 0.273 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 242.93 | mm | 0.972 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.22 deg, position 3 | 13.66 | mm | 0.273 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_2` (calculated 14.0177): the printed height is that without distortion.
