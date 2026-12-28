# Camera lens, 12 elements, 82.81 mm, f/1.86

- lens: US11307382B2/example-6
- source: US11307382B2
- example: Numerical Example 6, TABLE-US-00006 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 82.81
- f_number: 1.86
- half_field_deg: 14.64
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup apparatus
including the same". It has 12 elements with spherical surfaces only. The focal length is 82.81 mm
at f/1.86, with a half field of 14.64 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.64 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 173.807 | 3.27 | 1.618 / 63.4 | element 1 |
| 2 | -818.806 | 0.3 | air |  |
| 3 | 39.895 | 6.89 | 1.497 / 81.5 | element 2 |
| 4 | 198.596 | 6.01 | air |  |
| 5 | 37.106 | 4.3 | 1.59282 / 68.6 | element 3 |
| 6 | 86.491 | 1.58 | air |  |
| 7 | 777.888 | 1.2 | 1.69895 / 30.1 | element 4 |
| 8 | 30.01 | 14.19 | air |  |
| 9 | infinity | 4.15 | air | stop |
| 10 | 110.133 | 2.44 | 1.90043 / 37.4 | element 5 |
| 11 | -193.363 | 1.41 | air |  |
| 12 | -229.105 | 3.16 | 1.92286 / 20.9 | element 6 |
| 13 | -39.441 | 1 | 1.5927 / 35.3 | element 7 |
| 14 | 62.269 | 2.24 | air |  |
| 15 | 286.618 | 0.8 | 1.59349 / 67 | element 8 |
| 16 | 37.496 | 1.78 | air |  |
| 17 | 44.912 | 4.04 | 1.7725 / 49.6 | element 9 |
| 18 | -135.082 | 1.85 | air |  |
| 19 | -37.829 | 1.4 | 1.69895 / 30.1 | element 10 |
| 20 | 69.408 | 2.06 | air |  |
| 21 | 44.055 | 10.78 | 1.618 / 63.4 | element 11 |
| 22 | -42.519 | 10.88 | air |  |
| 23 | -27.659 | 1.6 | 1.5927 / 35.3 | element 12 |
| 24 | -57.25 | 14.515448 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 82.81 | mm | 0.331 | printed | TABLE-US-00006 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 14.49 | mm | 0.058 | printed | TABLE-US-00006 or the text next to it |
| ih | image height of the chief ray, magnitude | 14.64 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
