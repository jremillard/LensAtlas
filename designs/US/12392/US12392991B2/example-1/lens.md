# Camera lens, 15 elements, 85.4 mm, f/1.85

- lens: US12392991B2/example-1
- source: US12392991B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 85.4
- f_number: 1.85
- half_field_deg: 14.22
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup apparatus
having the same". It has 15 elements with spherical surfaces only. The focal length is 85.4 mm at
f/1.85, with a half field of 14.22 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.22 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.092 | 5.36 | 1.92286 / 20.9 | element 1 |
| 2 | 198.248 | 3.02 | air |  |
| 3 | 35.481 | 5.48 | 1.59522 / 67.7 | element 2 |
| 4 | 82.774 | 0.6 | air |  |
| 5 | 107.37 | 1.8 | 1.84666 / 23.8 | element 3 |
| 6 | 27.867 | 3.28 | air |  |
| 7 | 35.143 | 8 | 1.59522 / 67.7 | element 4 |
| 8 | -96.723 | 1.5 | 1.85478 / 24.8 | element 5 |
| 9 | 5640.333 | 2.02 | air |  |
| 10 | infinity | 2 | air | stop |
| 11 | -698.314 | 1 | 1.60311 / 60.6 | element 6 |
| 12 | 31.166 | 9.49 | air |  |
| 13 | 83.514 | 1.1 | 1.84666 / 23.8 | element 7 |
| 14 | 24.973 | 5.36 | 1.804 / 46.5 | element 8 |
| 15 | -1796.766 | 2 | air |  |
| 16 | -262.626 | 2.91 | 1.8081 / 22.8 | element 9 |
| 17 | -41.46 | 1 | 1.62588 / 35.7 | element 10 |
| 18 | 58.693 | 1.1 | air |  |
| 19 | 157.2 | 1.25 | 1.84666 / 23.8 | element 11 |
| 20 | 74.459 | 3.64 | air |  |
| 21 | 32.506 | 9.6 | 1.56384 / 60.7 | element 12 |
| 22 | -53.118 | 9.28 | air |  |
| 23 | -46.134 | 1.35 | 1.83481 / 42.7 | element 13 |
| 24 | 64.875 | 0.2 | air |  |
| 25 | 55.064 | 7.72 | 2.00069 / 25.5 | element 14 |
| 26 | -52.596 | 4.45 | air |  |
| 27 | -25.396 | 1.6 | 1.58913 / 61.1 | element 15 |
| 28 | -105.676 | 12 | air |  |
| 29 | infinity | 1.5 | 1.51633 / 64.1 |  |
| 30 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 85.4 | mm | 0.342 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 13.39 | mm | 0.0536 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 14.22 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
