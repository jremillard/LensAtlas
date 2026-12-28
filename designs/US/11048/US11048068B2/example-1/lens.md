# Telephoto lens, 17 elements, 588 mm, f/4.12

- lens: US11048068B2/example-1
- source: US11048068B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: telephoto lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 588
- f_number: 4.12
- half_field_deg: 2.11
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image capturing
apparatus including the same". It has 17 elements with spherical surfaces only. The focal length is
588 mm at f/4.12, with a half field of 2.11 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 2.11 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 273.587 | 14.64 | 1.53172 / 48.8 | element 1 |
| 2 | -1485.165 | 128.46 | air |  |
| 3 | 117.735 | 17.18 | 1.437 / 95.1 | element 2 |
| 4 | -340.216 | 3.8 | 1.738 / 32.3 | element 3 |
| 5 | 113.761 | 0.5 | air |  |
| 6 | 87.35 | 13.2 | 1.43387 / 95.1 | element 4 |
| 7 | 556.638 | 76.31 | air |  |
| 8 | infinity | 1.5 | air | stop |
| 9 | 81.222 | 13.94 | 1.8081 / 22.8 | element 5 |
| 10 | -94.963 | 1.5 | 1.90315 / 29.8 | element 6 |
| 11 | 67.02 | 41.89 | air |  |
| 12 | 131.816 | 1.99 | 1.8081 / 22.8 | element 7 |
| 13 | 55.592 | 5.71 | 1.90366 / 31.3 | element 8 |
| 14 | 250.974 | 7.77 | air |  |
| 15 | 69.133 | 4.58 | 1.85478 / 24.8 | element 9 |
| 16 | -102.654 | 1.62 | 1.76385 / 48.5 | element 10 |
| 17 | 43.635 | 2.75 | air |  |
| 18 | -106.232 | 1.57 | 1.91082 / 35.3 | element 11 |
| 19 | 154.026 | 8.63 | air |  |
| 20 | -98.673 | 3.72 | 1.51633 / 64.1 | element 12 |
| 21 | -35.168 | 1.7 | 1.59282 / 68.6 | element 13 |
| 22 | -74.809 | 20.26 | air |  |
| 23 | 168.218 | 7.73 | 1.738 / 32.3 | element 14 |
| 24 | -49.665 | 1.9 | 1.92286 / 18.9 | element 15 |
| 25 | -94.113 | 45.01 | air |  |
| 26 | -91.27 | 2 | 1.85025 / 30.1 | element 16 |
| 27 | 188.331 | 2.15 | air |  |
| 28 | 79.827 | 8.02 | 1.51742 / 52.4 | element 17 |
| 29 | -95.869 | 30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 588 | mm | 2.35 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 30 | mm | 0.294 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 2.11 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
