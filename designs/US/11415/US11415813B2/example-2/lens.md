# Camera lens, 16 elements, 80.01 mm, f/2.9

- lens: US11415813B2/example-2
- source: US11415813B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 80.01
- f_number: 2.9
- half_field_deg: 15.13
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image capturing
apparatus". It has 16 elements with spherical surfaces only. The focal length is 80.01 mm at f/2.9,
with a half field of 15.13 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 15.13 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1141.331 | 3.12 | 2.00069 / 25.5 | element 1 |
| 2 | -170.373 | 0.3 | air |  |
| 3 | 62.816 | 3.89 | 1.56907 / 71.3 | element 2 |
| 4 | 682.652 | 2.19 | air |  |
| 5 | -144.504 | 1.49 | 1.75211 / 25.1 | element 3 |
| 6 | 40.711 | 2.85 | air |  |
| 7 | 70.627 | 1.49 | 1.963 / 24.1 | element 4 |
| 8 | 46.406 | 5.02 | 1.618 / 63.4 | element 5 |
| 9 | -88.877 | 1.47 | air |  |
| 10 | 35.072 | 3.39 | 1.72916 / 54.7 | element 6 |
| 11 | 201.856 | 2.56 | air |  |
| 12 | -280.066 | 1.18 | 1.883 / 40.8 | element 7 |
| 13 | 45.199 | 1.79 | air |  |
| 14 | -583.132 | 1 | 1.863 / 41.5 | element 8 |
| 15 | 24.759 | 3.51 | 1.92286 / 18.9 | element 9 |
| 16 | 94.998 | 19.56 | air |  |
| 17 | infinity | 1.49 | air | stop |
| 18 | 129.932 | 3.72 | 1.7725 / 49.6 | element 10 |
| 19 | -51.02 | 0.2 | air |  |
| 20 | 57.349 | 5.89 | 1.64 / 60.1 | element 11 |
| 21 | -23.551 | 1.2 | 1.80518 / 25.4 | element 12 |
| 22 | -58.093 | 1.56 | air |  |
| 23 | -48.448 | 3.5 | 2.0033 / 28.3 | element 13 |
| 24 | -23.612 | 1.1 | 1.6779 / 50.7 | element 14 |
| 25 | 65.89 | 27.26 | air |  |
| 26 | -21.027 | 1.5 | 1.963 / 24.1 | element 15 |
| 27 | 23285.436 | 0.65 | air |  |
| 28 | 167.356 | 7.07 | 1.83481 / 42.7 | element 16 |
| 29 | -34.489 | 13.72 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 80.01 | mm | 0.32 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 13.72 | mm | 0.0549 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 15.13 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
