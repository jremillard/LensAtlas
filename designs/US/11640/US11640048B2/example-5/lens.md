# Zoom lens, 13 elements, 56.67 to 242.49 mm, f/4.31 to 7.1

- lens: US11640048B2/example-5
- source: US11640048B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 56.67 to 242.49
- f_number: 4.31 to 7.1
- half_field_deg: 13.55 to 3.22
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus and
image pickup system having the same". It has 13 elements with spherical surfaces only. The focal
length is 56.67 to 242.49 mm at f/4.31 to 7.1, with a half field of 13.55 to 3.22 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d6 | d12 | d17 | d19 | d22 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 56.67 | 4.31 | 13.55 | 3.01 | 26.07 | 20.2 | 13.25 | 7.84 | 13.85 |
| 2 | 105.86 | 5.34 | 7.35 | 32.98 | 20.47 | 15.18 | 8.34 | 9.56 | 27.67 |
| 3 | 242.49 | 7.1 | 3.22 | 58.01 | 2.97 | 11.48 | 1.49 | 13.67 | 51.61 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.985 | 1.65 | 1.83481 / 42.7 | element 1 |
| 2 | 39.045 | 5.95 | 1.497 / 81.5 | element 2 |
| 3 | -279.156 | d3 | air |  |
| 4 | -76.959 | 0.99 | 1.804 / 46.5 | element 3 |
| 5 | 18.668 | 2.91 | 1.90366 / 31.3 | element 4 |
| 6 | 53.245 | d6 | air |  |
| 7 | 109.956 | 1 | 2.001 / 29.1 | element 5 |
| 8 | 24.844 | 3.71 | 1.48749 / 70.2 | element 6 |
| 9 | -123.942 | 0.19 | air |  |
| 10 | 32.736 | 2.73 | 1.80518 / 25.4 | element 7 |
| 11 | 1295.532 | 7.07 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 129.135 | 1 | 2.00069 / 25.5 | element 8 |
| 14 | 27.579 | 4.7 | 1.51823 / 58.9 | element 9 |
| 15 | -33.552 | 0.2 | air |  |
| 16 | 29.417 | 2.67 | 1.58913 / 61.1 | element 10 |
| 17 | 150.654 | d17 | air |  |
| 18 | 51.89 | 1 | 1.618 / 63.4 | element 11 |
| 19 | 19.334 | d19 | air |  |
| 20 | -34.679 | 1 | 1.6779 / 55.3 | element 12 |
| 21 | 27.642 | 8.66 | 1.84666 / 23.8 | element 13 |
| 22 | 311.069 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 56.67 | mm | 0.227 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13.85 | mm | 0.0554 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 13.55 deg, position 1 | 13.66 | mm | 0.273 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 105.86 | mm | 0.423 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 27.67 | mm | 0.111 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 7.35 deg, position 2 | 13.66 | mm | 0.273 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 242.49 | mm | 0.97 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 51.61 | mm | 0.206 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.22 deg, position 3 | 13.66 | mm | 0.273 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_2` (calculated 13.9481): the printed height is that without distortion.
