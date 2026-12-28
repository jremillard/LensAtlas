# Camera lens, 12 elements, 82.79 mm, f/1.86

- lens: US11307382B2/example-1
- source: US11307382B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 82.79
- f_number: 1.86
- half_field_deg: 14.64
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup apparatus
including the same". It has 12 elements with spherical surfaces only. The focal length is 82.79 mm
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
| 1 | 109.67 | 3.89 | 1.60311 / 60.6 | element 1 |
| 2 | -13453.197 | 0.15 | air |  |
| 3 | 40.964 | 6.24 | 1.497 / 81.5 | element 2 |
| 4 | 152.598 | 9.64 | air |  |
| 5 | 35.061 | 4.1 | 1.59282 / 68.6 | element 3 |
| 6 | 77.304 | 1.29 | air |  |
| 7 | 306.296 | 1.2 | 1.72825 / 28.5 | element 4 |
| 8 | 29.098 | 10.1 | air |  |
| 9 | infinity | 2.42 | air | stop |
| 10 | 81.557 | 2.46 | 1.90043 / 37.4 | element 5 |
| 11 | -367.944 | 1.47 | air |  |
| 12 | -3014.564 | 1.2 | 1.64769 / 33.8 | element 6 |
| 13 | 57.651 | 2.98 | air |  |
| 14 | -197.606 | 2.79 | 1.92286 / 20.9 | element 7 |
| 15 | -37.449 | 1 | 1.72047 / 34.7 | element 8 |
| 16 | 46.613 | 3.18 | air |  |
| 17 | 54.242 | 5.78 | 1.67003 / 47.2 | element 9 |
| 18 | -68.72 | 1.54 | air |  |
| 19 | -38.31 | 1.4 | 1.56732 / 42.8 | element 10 |
| 20 | 82.874 | 0.82 | air |  |
| 21 | 48.826 | 9.38 | 1.7725 / 49.6 | element 11 |
| 22 | -51.165 | 10.69 | air |  |
| 23 | -31.058 | 1.6 | 1.84666 / 23.8 | element 12 |
| 24 | -64.222 | 15.894259 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 82.79 | mm | 0.331 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 15.89 | mm | 0.0636 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 14.64 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
