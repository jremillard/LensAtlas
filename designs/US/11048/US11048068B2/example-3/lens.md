# Telephoto lens, 17 elements, 390 mm, f/2.9

- lens: US11048068B2/example-3
- source: US11048068B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: telephoto lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 390
- f_number: 2.9
- half_field_deg: 3.18
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image capturing
apparatus including the same". It has 17 elements with spherical surfaces only. The focal length is
390 mm at f/2.9, with a half field of 3.18 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 3.18 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 219.712 | 14.09 | 1.6968 / 56.5 | element 1 |
| 2 | -22250.462 | 90.03 | air |  |
| 3 | 97.765 | 17.06 | 1.437 / 95.1 | element 2 |
| 4 | -358.054 | 3.17 | 1.738 / 32.3 | element 3 |
| 5 | 78.272 | 0.5 | air |  |
| 6 | 72.132 | 13.13 | 1.43387 / 95.1 | element 4 |
| 7 | 447.067 | 52.45 | air |  |
| 8 | infinity | 1.25 | air | stop |
| 9 | 68.523 | 9.59 | 2.00272 / 19.3 | element 5 |
| 10 | -1500.656 | 1.5 | 2.00069 / 25.5 | element 6 |
| 11 | 53.294 | 31.49 | air |  |
| 12 | 65.142 | 1.5 | 2.00272 / 19.3 | element 7 |
| 13 | 53.418 | 5.96 | 1.65844 / 50.9 | element 8 |
| 14 | 472.766 | 2.5 | air |  |
| 15 | 201.708 | 2.83 | 2.00272 / 19.3 | element 9 |
| 16 | -495.946 | 1.35 | 1.7725 / 49.6 | element 10 |
| 17 | 68.571 | 2.97 | air |  |
| 18 | -122.374 | 1.31 | 1.53775 / 74.7 | element 11 |
| 19 | 177.165 | 7.4 | air |  |
| 20 | -284.467 | 7.64 | 1.54072 / 47.2 | element 12 |
| 21 | -24.365 | 1.42 | 1.67 / 57.3 | element 13 |
| 22 | 133.379 | 7.27 | air |  |
| 23 | 135.474 | 12.39 | 1.85026 / 32.3 | element 14 |
| 24 | -30.486 | 1.55 | 2.00272 / 19.3 | element 15 |
| 25 | -48.631 | 27.91 | air |  |
| 26 | -40.218 | 1.67 | 2.00069 / 25.5 | element 16 |
| 27 | -510.475 | 0.8 | air |  |
| 28 | 66.206 | 8.64 | 1.51633 / 64.1 | element 17 |
| 29 | -107.458 | 30.61 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 390 | mm | 1.56 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 30.61 | mm | 0.195 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 3.18 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
