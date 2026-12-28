# Zoom lens, 8 elements, 2.9 to 6.94 mm, f/2.16 to 3

- lens: US11681129B2/example-1
- source: US11681129B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.9 to 6.94
- f_number: 2.16 to 3
- half_field_deg: 48.22 to 25.01
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens, lens apparatus, and image pickup
apparatus". It has 8 elements with spherical surfaces only. The focal length is 2.9 to 6.94 mm at
f/2.16 to 3, with a half field of 48.22 to 25.01 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d16 |
|---|---|---|---|---|---|
| 1 | 2.9 | 2.16 | 48.22 | 10.94 | 5.39 |
| 2 | 4.92 | 2.57 | 33.37 | 4.15 | 7.88 |
| 3 | 6.94 | 3 | 25.01 | 1.33 | 10.37 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.72 | 0.9 | 1.90366 / 31.3 | element 1 |
| 2 | 5.046 | 3.61 | air |  |
| 3 | -18.634 | 0.6 | 1.6968 / 55.5 | element 2 |
| 4 | 11.881 | 0.41 | air |  |
| 5 | 11.012 | 2.2 | 1.95906 / 17.5 | element 3 |
| 6 | 95.453 | d6 | air |  |
| 7 | infinity | 0.1 | air | stop |
| 8 | 13.572 | 2.47 | 1.497 / 81.5 | element 4 |
| 9 | -5.238 | 0.5 | 1.84666 / 23.8 | element 5 |
| 10 | -9.8 | 0.1 | air |  |
| 11 | 5.872 | 3.46 | 1.80518 / 25.4 | element 6 |
| 12 | 4.44 | 0.34 | air |  |
| 13 | 8.079 | 2.43 | 1.59522 / 67.7 | element 7 |
| 14 | -4.394 | 0.15 | air |  |
| 15 | -3.962 | 0.5 | 1.9165 / 31.6 | element 8 |
| 16 | -7.303 | d16 | air |  |
| 17 | infinity | 0.5 | 1.52 / 61.4 |  |
| 18 | infinity | 0.36 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.9 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.36 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 48.22 deg, position 1 | 3.24 | mm | 0.0648 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 4.92 | mm | 0.0197 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.36 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 33.37 deg, position 2 | 3.24 | mm | 0.0648 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 6.94 | mm | 0.0278 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.36 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 25.01 deg, position 3 | 3.24 | mm | 0.0648 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 2.33064), `ih_2` (calculated 2.85067), `ih_3` (calculated
  3.04121): the printed height is that without distortion.
- **Doubtful value** `bf_2` (calculated 0.369517): printed BF 0.36 is the fixed last spacing;
  paraxial image at this position is 0.3695.
- **Doubtful value** `bf_3` (calculated 0.366111): printed BF 0.36 is the fixed last spacing;
  paraxial image is 0.3661.
