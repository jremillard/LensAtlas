# Camera lens, 16 elements, 80.45 mm, f/2.9

- lens: US11415813B2/example-1
- source: US11415813B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 80.45
- f_number: 2.9
- half_field_deg: 15.05
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image capturing
apparatus". It has 16 elements with spherical surfaces only. The focal length is 80.45 mm at f/2.9,
with a half field of 15.05 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 15.05 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 266.663 | 3.37 | 1.92286 / 18.9 | element 1 |
| 2 | -232.817 | 0.29 | air |  |
| 3 | 53.243 | 3.94 | 1.53775 / 74.7 | element 2 |
| 4 | 244.493 | 2.26 | air |  |
| 5 | -206.031 | 1.49 | 1.8081 / 22.8 | element 3 |
| 6 | 38.707 | 3.57 | air |  |
| 7 | 113.993 | 4.63 | 1.6968 / 56.5 | element 4 |
| 8 | -50.44 | 1.49 | 1.89286 / 20.4 | element 5 |
| 9 | -79.587 | 1.44 | air |  |
| 10 | 35.848 | 3.44 | 1.72916 / 54.7 | element 6 |
| 11 | 237.265 | 2.43 | air |  |
| 12 | -468.325 | 1.18 | 1.91082 / 35.3 | element 7 |
| 13 | 42.384 | 2.3 | air |  |
| 14 | -133.981 | 1 | 1.883 / 40.8 | element 8 |
| 15 | 32.005 | 3.56 | 1.92286 / 18.9 | element 9 |
| 16 | 1478.063 | 19.41 | air |  |
| 17 | infinity | 1.5 | air | stop |
| 18 | 153.365 | 3.63 | 1.788 / 47.4 | element 10 |
| 19 | -50.098 | 0.2 | air |  |
| 20 | 60.117 | 5.67 | 1.67 / 57.3 | element 11 |
| 21 | -23.966 | 1.21 | 1.80518 / 25.4 | element 12 |
| 22 | -68.247 | 1.62 | air |  |
| 23 | -52.772 | 4.32 | 2.00069 / 25.5 | element 13 |
| 24 | -23.931 | 1.1 | 1.7 / 48.1 | element 14 |
| 25 | 61.92 | 25.48 | air |  |
| 26 | -20.736 | 1.5 | 1.963 / 24.1 | element 15 |
| 27 | 1853.066 | 0.61 | air |  |
| 28 | 147.374 | 7.32 | 1.788 / 47.4 | element 16 |
| 29 | -32.824 | 13.72 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 80.45 | mm | 0.322 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 13.72 | mm | 0.0549 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 15.05 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
