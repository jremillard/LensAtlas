# Zoom lens, 8 elements, 3.4 to 8.5 mm, f/2.27 to 3.5

- lens: US11681129B2/example-2
- source: US11681129B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.4 to 8.5
- f_number: 2.27 to 3.5
- half_field_deg: 43.62 to 20.87
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens, lens apparatus, and image pickup
apparatus". It has 8 elements with spherical surfaces only. The focal length is 3.4 to 8.5 mm at
f/2.27 to 3.5, with a half field of 43.62 to 20.87 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d15 |
|---|---|---|---|---|---|
| 1 | 3.4 | 2.27 | 43.62 | 11.23 | 5.76 |
| 2 | 5.95 | 2.86 | 28.58 | 4.06 | 8.98 |
| 3 | 8.5 | 3.5 | 20.87 | 1.2 | 12.2 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.926 | 0.6 | 1.90366 / 31.3 | element 1 |
| 2 | 5.286 | 2.65 | air |  |
| 3 | -16.5 | 0.4 | 1.72916 / 54.7 | element 2 |
| 4 | 16.398 | 0.37 | air |  |
| 5 | 12.284 | 1.67 | 1.92286 / 18.9 | element 3 |
| 6 | -126.006 | d6 | air |  |
| 7 | infinity | 0.1 | air | stop |
| 8 | 11.018 | 0.3 | 1.84666 / 23.8 | element 4 |
| 9 | 5.5 | 2.17 | 1.497 / 81.5 | element 5 |
| 10 | -19.883 | 0.1 | air |  |
| 11 | 5.65 | 3.93 | 1.84666 / 23.8 | element 6 |
| 12 | 4.302 | 0.88 | air |  |
| 13 | 7.8 | 3.13 | 1.59522 / 67.7 | element 7 |
| 14 | -3.63 | 0.5 | 1.90366 / 31.3 | element 8 |
| 15 | -7.222 | d15 | air |  |
| 16 | infinity | 0.8 | 1.52 / 61.4 |  |
| 17 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.4 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.37 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 43.62 deg, position 1 | 3.24 | mm | 0.0648 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 5.95 | mm | 0.0238 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.37 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 28.58 deg, position 2 | 3.24 | mm | 0.0648 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 8.5 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.37 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 20.87 deg, position 3 | 3.24 | mm | 0.0648 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 2.46962), `ih_2` (calculated 2.93927), `ih_3` (calculated
  3.09017): the printed height is that without distortion.
- **Doubtful value** `bf_2` (calculated 0.388349): printed BF 0.37 is the fixed last spacing;
  paraxial image is 0.388.
- **Doubtful value** `bf_3` (calculated 0.398005): printed BF 0.37 is the fixed last spacing;
  paraxial image is 0.398.
