# Camera lens, 13 elements, 82.79 mm, f/1.86

- lens: US11307382B2/example-7
- source: US11307382B2
- example: Numerical Example 7, TABLE-US-00007 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 82.79
- f_number: 1.86
- half_field_deg: 14.65
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup apparatus
including the same". It has 13 elements with spherical surfaces only. The focal length is 82.79 mm
at f/1.86, with a half field of 14.65 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.65 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 117.345 | 3.86 | 1.60311 / 60.6 | element 1 |
| 2 | -1761.216 | 0.15 | air |  |
| 3 | 40.828 | 6.33 | 1.497 / 81.5 | element 2 |
| 4 | 158.671 | 9.37 | air |  |
| 5 | 35.845 | 3.99 | 1.59282 / 68.6 | element 3 |
| 6 | 76.461 | 1.43 | air |  |
| 7 | 421.299 | 1.2 | 1.69895 / 30.1 | element 4 |
| 8 | 29.235 | 10.28 | air |  |
| 9 | infinity | 2.28 | air | stop |
| 10 | 85.074 | 1.2 | 1.85478 / 24.8 | element 5 |
| 11 | 48.139 | 3.42 | 1.91082 / 35.3 | element 6 |
| 12 | -314.625 | 1.48 | air |  |
| 13 | 760.079 | 1.2 | 1.69895 / 30.1 | element 7 |
| 14 | 55.173 | 2.93 | air |  |
| 15 | -218.16 | 2.72 | 1.92286 / 20.9 | element 8 |
| 16 | -37.679 | 1 | 1.72047 / 34.7 | element 9 |
| 17 | 44.097 | 2.72 | air |  |
| 18 | 57.038 | 5.27 | 1.66998 / 39.3 | element 10 |
| 19 | -70.744 | 1.6 | air |  |
| 20 | -36.896 | 1.4 | 1.57501 / 41.5 | element 11 |
| 21 | 93.293 | 0.42 | air |  |
| 22 | 47.909 | 9.45 | 1.7725 / 49.6 | element 12 |
| 23 | -47.516 | 9.77 | air |  |
| 24 | -29.905 | 1.6 | 1.84666 / 23.8 | element 13 |
| 25 | -59.414 | 16.257906 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 82.79 | mm | 0.331 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 16.26 | mm | 0.065 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 14.65 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
