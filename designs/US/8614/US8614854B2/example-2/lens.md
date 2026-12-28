# Zoom lens, 19 elements, 102.2 to 390.01 mm, f/4.1 to 5.9

- lens: US8614854B2/example-2
- source: US8614854B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 102.2 to 390.01
- f_number: 4.1 to 5.9
- half_field_deg: 11.95 to 3.18
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus". It has 19
elements with spherical surfaces only. The focal length is 102.2 to 390.01 mm at f/4.1 to 5.9, with
a half field of 11.95 to 3.18 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d16 | d19 | d26 | d34 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 102.2 | 4.1 | 11.95 | 4.3 | 28.74 | 6.73 | 26.03 | 19.98 | 51.229908 |
| 2 | 200 | 4.55 | 6.17 | 35 | 9.52 | 33.56 | 18.42 | 16.74 | 54.425597 |
| 3 | 390.01 | 5.9 | 3.18 | 64.3 | 1.28 | 50.14 | 10.08 | 1.3 | 69.855719 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 112.245 | 8.24 | 1.48749 / 70.2 | element 1 |
| 2 | 818.546 | 8.56 | air |  |
| 3 | 112.24 | 2.4 | 1.65412 / 39.7 | element 2 |
| 4 | 57 | 12.49 | 1.497 / 81.5 | element 3 |
| 5 | 460.632 | d5 | air |  |
| 6 | -134.957 | 1.3 | 1.83481 / 42.7 | element 4 |
| 7 | 73.912 | 3.44 | air |  |
| 8 | -169.877 | 1.2 | 1.63854 / 55.4 | element 5 |
| 9 | 49.778 | 4.29 | 1.84666 / 23.8 | element 6 |
| 10 | 384.898 | d10 | air |  |
| 11 | 94.644 | 5.25 | 1.497 / 81.5 | element 7 |
| 12 | -65.896 | 1.39 | air |  |
| 13 | 142.384 | 4.98 | 1.60311 / 60.6 | element 8 |
| 14 | -49.084 | 1.3 | 1.85026 / 32.3 | element 9 |
| 15 | -219.291 | 1 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | -56.853 | 1.2 | 1.70154 / 41.2 | element 10 |
| 18 | 42.487 | 3.72 | 1.80518 / 25.4 | element 11 |
| 19 | 2312.557 | d19 | air |  |
| 20 | -237.307 | 3.24 | 1.6968 / 55.5 | element 12 |
| 21 | -56.242 | 0.15 | air |  |
| 22 | 93.548 | 5.62 | 1.60311 / 60.6 | element 13 |
| 23 | -48.146 | 1.2 | 1.84666 / 23.8 | element 14 |
| 24 | -267.638 | 0.15 | air |  |
| 25 | 54.136 | 2.69 | 1.7725 / 49.6 | element 15 |
| 26 | 111.893 | d26 | air |  |
| 27 | 69.759 | 1.2 | 1.883 / 40.8 | element 16 |
| 28 | 27.923 | 3.63 | air |  |
| 29 | -812.233 | 3.73 | 1.80518 / 25.4 | element 17 |
| 30 | -35.322 | 0.15 | air |  |
| 31 | -33.777 | 1.2 | 1.883 / 40.8 | element 18 |
| 32 | 84.416 | 3.29 | air |  |
| 33 | 52.523 | 4.16 | 1.69895 / 30.1 | element 19 |
| 34 | 347.061 | d34 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 102.2 | mm | 0.409 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 51.23 | mm | 0.205 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 11.95 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 200 | mm | 0.8 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 54.42 | mm | 0.218 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 6.17 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 390.01 | mm | 1.56 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 69.84 | mm | 0.279 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.18 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_2` (calculated 22.1103), `ih_3` (calculated 22.2526): the printed height
  is that without distortion.
