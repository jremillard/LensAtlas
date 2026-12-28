# Camera lens, 15 elements, 100 mm, f/2.92

- lens: US7864451B2/example-1
- source: US7864451B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.92
- half_field_deg: 12.21
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Imaging lens and image pickup apparatus
including the same". It has 15 elements with spherical surfaces only. The focal length is 100 mm at
f/2.92, with a half field of 12.21 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.21 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 131.951 | 5.7 | 1.72916 / 54.7 | element 1 |
| 2 | -125.378 | 0.15 | air |  |
| 3 | 44.495 | 5.2 | 1.72916 / 54.7 | element 2 |
| 4 | 319.495 | 1.58 | air |  |
| 5 | -182.557 | 1.8 | 1.801 / 35 | element 3 |
| 6 | 40.762 | 0.78 | air |  |
| 7 | 38.343 | 5.78 | 1.497 / 81.5 | element 4 |
| 8 | -140.691 | 1.31 | air |  |
| 9 | -248.519 | 1.4 | 1.72047 / 34.7 | element 5 |
| 10 | 27.422 | 4.3 | air |  |
| 11 | -74.738 | 1.31 | 1.53172 / 48.8 | element 6 |
| 12 | 29.897 | 4.4 | 1.84666 / 23.9 | element 7 |
| 13 | 1984.002 | 21.73 | air |  |
| 14 | infinity | 2.14 | air |  |
| 15 | infinity | 3.53 | air | stop |
| 16 | -64.028 | 2.12 | 1.801 / 35 | element 8 |
| 17 | -49.358 | 18.54 | air |  |
| 18 | 124.805 | 3.85 | 1.618 / 63.4 | element 9 |
| 19 | -69.793 | 0.48 | air |  |
| 20 | 62.29 | 5.28 | 1.72916 / 54.7 | element 10 |
| 21 | -58.324 | 1.93 | 1.84666 / 23.9 | element 11 |
| 22 | 177.251 | 3 | air |  |
| 23 | -252.715 | 2.89 | 1.84666 / 23.9 | element 12 |
| 24 | -68.669 | 1.44 | 1.71999 / 50.2 | element 13 |
| 25 | 41.129 | 6.97 | air |  |
| 26 | -57.78 | 2.41 | 1.6134 / 44.3 | element 14 |
| 27 | -162.955 | 0.15 | air |  |
| 28 | 79.421 | 4.4 | 1.7432 / 49.3 | element 15 |
| 29 | -134.415 | 48.35 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 48.35 | mm | 0.193 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 12.21 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
