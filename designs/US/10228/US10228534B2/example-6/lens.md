# Telephoto lens, 15 elements, 489.05 mm, f/4.12

- lens: US10228534B2/example-6
- source: US10228534B2
- example: Numerical Example 6, TABLE-US-00006 in text.md
- type: telephoto lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 489.05
- f_number: 4.12
- half_field_deg: 2.53
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Optical system and image pickup
apparatus including the same". It has 15 elements with spherical surfaces only. The focal length is
489.05 mm at f/4.12, with a half field of 2.53 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 2.53 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 303.613 | 11.69 | 1.54814 / 45.8 | element 1 |
| 2 | -720.087 | 95 | air |  |
| 3 | 145.704 | 14.21 | 1.43387 / 95.1 | element 2 |
| 4 | -228.748 | 0.3 | air |  |
| 5 | -214.415 | 3.5 | 1.7495 / 35.3 | element 3 |
| 6 | 190.939 | 2 | air |  |
| 7 | 78.997 | 14.38 | 1.43387 / 95.1 | element 4 |
| 8 | 1108.619 | 1 | air |  |
| 9 | 54.119 | 3.5 | 1.738 / 32.3 | element 5 |
| 10 | 47.476 | 66.65 | air |  |
| 11 | 87.668 | 4.79 | 1.80809 / 22.8 | element 6 |
| 12 | 171.534 | 2 | 1.91082 / 35.3 | element 7 |
| 13 | 66.228 | 7.96 | air |  |
| 14 | infinity | 24.52 | air | stop |
| 15 | 76.142 | 1.85 | 1.90366 / 31.3 | element 8 |
| 16 | 75.6 | 3.27 | 1.53775 / 74.7 | element 9 |
| 17 | 778.003 | 2 | air |  |
| 18 | 123.763 | 3.56 | 1.84666 / 23.8 | element 10 |
| 19 | -70.153 | 1.61 | 1.7725 / 49.6 | element 11 |
| 20 | 41.736 | 3.54 | air |  |
| 21 | -68.635 | 1.5 | 1.91082 / 35.3 | element 12 |
| 22 | -1082.263 | 4.25 | air |  |
| 23 | -62.341 | 2.4 | 1.673 / 38.1 | element 13 |
| 24 | -48.987 | 31.15 | air |  |
| 25 | 107.183 | 8.24 | 1.673 / 38.1 | element 14 |
| 26 | -54.39 | 1.8 | 1.80809 / 22.8 | element 15 |
| 27 | -153.673 | 94.42 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 489.05 | mm | 1.96 | printed | TABLE-US-00006 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 94.42 | mm | 0.378 | printed | TABLE-US-00006 or the text next to it |
| ih | image height of the chief ray, magnitude | 2.53 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
