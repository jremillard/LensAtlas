# Telephoto lens, 16 elements, 490 mm, f/4.12

- lens: US10746974B2/embodiment-4
- source: US10746974B2
- example: Numerical Embodiment 4, TABLE-US-00004 in text.md
- type: telephoto lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 490
- f_number: 4.12
- half_field_deg: 2.53
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by CANON KABUSHIKI KAISHA from the patent "Optical system and imaging apparatus
including the same". It has 16 elements with spherical surfaces only. The focal length is 490 mm at
f/4.12, with a half field of 2.53 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 2.53 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 201.829 | 12.65 | 1.43875 / 94.66 | element 1 |
| 2 | -2584.782 | 145.6 | air |  |
| 3 | 99.23 | 10.81 | 1.43875 / 94.66 | element 2 |
| 4 | -674.848 | 0.62 | air |  |
| 5 | -421.257 | 1.85 | 1.83481 / 42.73 | element 3 |
| 6 | 153.735 | 0.11 | air |  |
| 7 | 80.555 | 8.63 | 1.43875 / 94.66 | element 4 |
| 8 | 368.255 | 28.36 | air |  |
| 9 | 74.699 | 2.9 | 2.00272 / 19.32 | element 5 |
| 10 | 98.791 | 0.15 | air |  |
| 11 | 78.098 | 2.1 | 1.83481 / 42.74 | element 6 |
| 12 | 38.833 | 8.54 | 1.437 / 95.1 | element 7 |
| 13 | 135.622 | 12.05 | air |  |
| 14 | infinity | 3.76 | air | stop |
| 15 | 750.127 | 1.6 | 1.59522 / 67.74 | element 8 |
| 16 | 70.99 | 30.8 | air |  |
| 17 | 293.983 | 1.3 | 1.89286 / 20.36 | element 9 |
| 18 | 47.43 | 4.93 | 1.8061 / 33.27 | element 10 |
| 19 | -203.081 | 13.38 | air |  |
| 20 | 96.113 | 4.04 | 1.6668 / 33.05 | element 11 |
| 21 | -51.209 | 1.3 | 1.59522 / 67.74 | element 12 |
| 22 | 50.541 | 2.76 | air |  |
| 23 | -130.758 | 1.1 | 1.7725 / 49.6 | element 13 |
| 24 | 65.161 | 4.17 | air |  |
| 25 | 75.415 | 2.87 | 1.76182 / 26.52 | element 14 |
| 26 | -562.596 | 32.03 | air |  |
| 27 | 67.718 | 4.61 | 1.66565 / 35.64 | element 15 |
| 28 | -1350.843 | 1.5 | 1.92286 / 20.88 | element 16 |
| 29 | 142.992 | 5 | air |  |
| 30 | infinity | 2.2 | 1.51633 / 64.14 |  |
| 31 | infinity | 59.42 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 490 | mm | 1.96 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 65.87 | mm | 0.263 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 2.53 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
