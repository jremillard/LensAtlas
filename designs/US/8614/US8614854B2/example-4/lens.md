# Zoom lens, 19 elements, 72.2 to 289.98 mm, f/4.05 to 5.89

- lens: US8614854B2/example-4
- source: US8614854B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.2 to 289.98
- f_number: 4.05 to 5.89
- half_field_deg: 16.68 to 4.27
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus". It has 19
elements with spherical surfaces only. The focal length is 72.2 to 289.98 mm at f/4.05 to 5.89, with
a half field of 16.68 to 4.27 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d16 | d19 | d26 | d32 | d34 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 72.2 | 4.05 | 16.68 | 11.03 | 26.31 | 4.67 | 16.24 | 13.7 | 2.12 | 39.172717 |
| 2 | 135 | 4.25 | 9.1 | 41.03 | 15.63 | 21.45 | 10.14 | 10.88 | 4.97 | 39.176591 |
| 3 | 289.98 | 5.89 | 4.27 | 65.03 | 1.28 | 44.06 | 1.88 | 1 | 14.84 | 39.142261 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 116.158 | 5.57 | 1.48749 / 70.2 | element 1 |
| 2 | -1084.393 | 0.15 | air |  |
| 3 | 90.705 | 2.4 | 1.6134 / 44.3 | element 2 |
| 4 | 53.198 | 5.71 | 1.43875 / 94.9 | element 3 |
| 5 | 265.645 | d5 | air |  |
| 6 | 306.636 | 2.97 | 1.84666 / 23.8 | element 4 |
| 7 | -57.64 | 1.2 | 1.804 / 46.6 | element 5 |
| 8 | 67.05 | 2.35 | air |  |
| 9 | -71.849 | 1.2 | 1.83481 / 42.7 | element 6 |
| 10 | 174.072 | d10 | air |  |
| 11 | 157.78 | 1.2 | 1.84666 / 23.8 | element 7 |
| 12 | 52.668 | 3.88 | 1.60311 / 60.6 | element 8 |
| 13 | -81.344 | 0.15 | air |  |
| 14 | 48.254 | 4.28 | 1.497 / 81.5 | element 9 |
| 15 | -297.221 | 1 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | -38.358 | 1.2 | 1.63854 / 55.4 | element 10 |
| 18 | 40.466 | 3.03 | 1.84666 / 23.8 | element 11 |
| 19 | 280.105 | d19 | air |  |
| 20 | -133.734 | 3.03 | 1.6968 / 55.5 | element 12 |
| 21 | -35.225 | 0.15 | air |  |
| 22 | 199.391 | 4.2 | 1.48749 / 70.2 | element 13 |
| 23 | -28.129 | 1 | 1.84666 / 23.8 | element 14 |
| 24 | -81.84 | 0.15 | air |  |
| 25 | 58.012 | 2.52 | 1.6968 / 55.5 | element 15 |
| 26 | 1167.596 | d26 | air |  |
| 27 | -169.221 | 1.1 | 1.834 / 37.2 | element 16 |
| 28 | 52.668 | 2.41 | air |  |
| 29 | 97.909 | 4.83 | 1.80518 / 25.4 | element 17 |
| 30 | -40.123 | 4.41 | air |  |
| 31 | -32.997 | 1.1 | 1.804 / 46.6 | element 18 |
| 32 | 59.999 | d32 | air |  |
| 33 | 40.936 | 3.66 | 1.48749 / 70.2 | element 19 |
| 34 | 116.651 | d34 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.2 | mm | 0.289 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39.16 | mm | 0.157 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 16.68 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 135 | mm | 0.54 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 39.15 | mm | 0.157 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 9.1 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 289.98 | mm | 1.16 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 39.11 | mm | 0.156 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.27 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih_1` (calculated 21.198): the printed height is that without distortion.
