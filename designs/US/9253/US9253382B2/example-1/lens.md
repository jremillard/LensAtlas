# Zoom lens, 15 elements, 56.58 to 241.47 mm, f/4.15 to 5.88

- lens: US9253382B2/example-1
- source: US9253382B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 56.58 to 241.47
- f_number: 4.15 to 5.88
- half_field_deg: 13.57 to 3.24
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
15 elements with spherical surfaces only. The focal length is 56.58 to 241.47 mm at f/4.15 to 5.88,
with a half field of 13.57 to 3.24 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d10 | d16 | d22 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 56.58 | 4.15 | 13.57 | 7 | 29.92 | 21.9 | 2 | 4.47 |
| 2 | 134.04 | 5.15 | 5.82 | 38.31 | 12.19 | 14.16 | 5.04 | 26.9 |
| 3 | 241.47 | 5.88 | 3.24 | 58 | 1 | 17.23 | 4 | 36.06 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 75.822 | 4.04 | 1.48749 / 70.2 | element 1 |
| 2 | -1012.039 | 0.15 | air |  |
| 3 | 103.585 | 1.5 | 1.65412 / 39.7 | element 2 |
| 4 | 40.402 | 6.21 | 1.48749 / 70.2 | element 3 |
| 5 | 309.896 | d5 | air |  |
| 6 | -175.936 | 1 | 1.72916 / 54.7 | element 4 |
| 7 | 21.469 | 3.11 | 1.84666 / 23.8 | element 5 |
| 8 | 56.355 | 1.83 | air |  |
| 9 | -46.811 | 1 | 1.804 / 46.6 | element 6 |
| 10 | 301.065 | d10 | air |  |
| 11 | 60.758 | 3.11 | 1.618 / 63.3 | element 7 |
| 12 | -57.019 | 7.14 | air |  |
| 13 | 32.897 | 4.48 | 1.51633 / 64.1 | element 8 |
| 14 | -37.17 | 1 | 1.90366 / 31.3 | element 9 |
| 15 | 151.138 | 2 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | -2306.862 | 1 | 1.7495 / 35.3 | element 10 |
| 18 | 37.719 | 0.83 | air |  |
| 19 | 82.429 | 2.64 | 1.60311 / 60.6 | element 11 |
| 20 | -39.842 | 0.1 | air |  |
| 21 | 25.327 | 2.34 | 1.54072 / 47.2 | element 12 |
| 22 | 87.278 | d22 | air |  |
| 23 | -48.163 | 1.33 | 1.80518 / 25.4 | element 13 |
| 24 | -31.164 | 4.85 | air |  |
| 25 | -26.539 | 0.7 | 1.51823 / 58.9 | element 14 |
| 26 | 40.439 | d26 | air |  |
| 27 | 44.282 | 1.55 | 1.68893 / 31.1 | element 15 |
| 28 | 59.437 | 37.49 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 56.58 | mm | 0.226 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.49 | mm | 0.15 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 13.57 deg, position 1 | 13.66 | mm | 0.273 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 134.04 | mm | 0.536 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 37.49 | mm | 0.15 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 5.82 deg, position 2 | 13.66 | mm | 0.273 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 241.47 | mm | 0.966 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 37.49 | mm | 0.15 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.24 deg, position 3 | 13.66 | mm | 0.273 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 13.3295): the printed height is that without distortion.
