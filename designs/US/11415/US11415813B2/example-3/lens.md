# Camera lens, 16 elements, 79.99 mm, f/2.9

- lens: US11415813B2/example-3
- source: US11415813B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 79.99
- f_number: 2.9
- half_field_deg: 15.13
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image capturing
apparatus". It has 16 elements with spherical surfaces only. The focal length is 79.99 mm at f/2.9,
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
| 1 | 111.015 | 3.47 | 1.91082 / 35.3 | element 1 |
| 2 | -609.898 | 0.3 | air |  |
| 3 | 75.405 | 3.19 | 1.497 / 81.5 | element 2 |
| 4 | 1647.947 | 1.6 | air |  |
| 5 | -214.471 | 1.49 | 2.0033 / 28.3 | element 3 |
| 6 | 41.903 | 3.07 | air |  |
| 7 | 118.024 | 4.99 | 1.863 / 41.5 | element 4 |
| 8 | -36.087 | 1.48 | 1.92286 / 18.9 | element 5 |
| 9 | -74.642 | 1.42 | air |  |
| 10 | 34.162 | 3.38 | 1.72916 / 54.7 | element 6 |
| 11 | 144.463 | 2.79 | air |  |
| 12 | -234.314 | 1.18 | 2.001 / 29.1 | element 7 |
| 13 | 41.516 | 2.84 | air |  |
| 14 | -67.027 | 1 | 1.883 / 40.8 | element 8 |
| 15 | 30.423 | 4.58 | 1.92286 / 18.9 | element 9 |
| 16 | -103.779 | 16.39 | air |  |
| 17 | infinity | 1.49 | air | stop |
| 18 | 220.443 | 3.71 | 1.755 / 52.3 | element 10 |
| 19 | -49.53 | 0.2 | air |  |
| 20 | 60.975 | 6.73 | 1.67 / 57.3 | element 11 |
| 21 | -21.397 | 1.2 | 1.75211 / 25.1 | element 12 |
| 22 | -61.158 | 1.79 | air |  |
| 23 | -52.086 | 4.12 | 2.00069 / 25.5 | element 13 |
| 24 | -22.361 | 1.1 | 1.741 / 52.6 | element 14 |
| 25 | 72.458 | 26.93 | air |  |
| 26 | -18.785 | 1.5 | 1.92286 / 18.9 | element 15 |
| 27 | -268.678 | 0.79 | air |  |
| 28 | 192.811 | 7.45 | 1.7725 / 49.6 | element 16 |
| 29 | -32.183 | 13.72 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 79.99 | mm | 0.32 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 13.72 | mm | 0.0549 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 15.13 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih` (calculated 22.085): the printed height is that without distortion.
