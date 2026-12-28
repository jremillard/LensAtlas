# Camera lens, 16 elements, 80.11 mm, f/2.9

- lens: US11415813B2/example-4
- source: US11415813B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: camera lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 80.11
- f_number: 2.9
- half_field_deg: 15.11
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image capturing
apparatus". It has 16 elements with spherical surfaces only. The focal length is 80.11 mm at f/2.9,
with a half field of 15.11 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 15.11 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -530.713 | 3.23 | 1.95375 / 32.3 | element 1 |
| 2 | -109.904 | 0.27 | air |  |
| 3 | 55.15 | 4.13 | 1.72916 / 54.7 | element 2 |
| 4 | 569.534 | 2.24 | air |  |
| 5 | -133.308 | 1.48 | 1.84666 / 23.8 | element 3 |
| 6 | 44.47 | 2.4 | air |  |
| 7 | 65.506 | 1.48 | 1.963 / 24.1 | element 4 |
| 8 | 46.224 | 4.67 | 1.497 / 81.5 | element 5 |
| 9 | -98.795 | 1.46 | air |  |
| 10 | 39.019 | 3.16 | 1.863 / 41.5 | element 6 |
| 11 | 283.687 | 2.42 | air |  |
| 12 | -272.434 | 1.17 | 1.91082 / 35.3 | element 7 |
| 13 | 37.118 | 2.38 | air |  |
| 14 | -126.26 | 1 | 1.883 / 40.8 | element 8 |
| 15 | 28.414 | 3.74 | 1.92286 / 18.9 | element 9 |
| 16 | -10767.93 | 19.21 | air |  |
| 17 | infinity | 1.48 | air | stop |
| 18 | 90.766 | 4.12 | 1.72916 / 54.7 | element 10 |
| 19 | -49.592 | 0.2 | air |  |
| 20 | 52.638 | 6.2 | 1.618 / 63.4 | element 11 |
| 21 | -22.652 | 1.73 | 1.74077 / 27.8 | element 12 |
| 22 | -66.439 | 1.64 | air |  |
| 23 | -51.024 | 4.39 | 2.0033 / 28.3 | element 13 |
| 24 | -22.059 | 1.1 | 1.726 / 53.6 | element 14 |
| 25 | 61.612 | 25.35 | air |  |
| 26 | -19.244 | 1.5 | 1.92286 / 18.9 | element 15 |
| 27 | -115.942 | 1.85 | air |  |
| 28 | 431.043 | 6.44 | 1.83481 / 42.7 | element 16 |
| 29 | -36.89 | 13.72 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 80.11 | mm | 0.32 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 13.72 | mm | 0.0549 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 15.11 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
