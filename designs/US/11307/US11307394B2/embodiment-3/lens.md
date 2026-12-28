# Telephoto lens, 13 elements, 392.56 mm, f/2.9

- lens: US11307394B2/embodiment-3
- source: US11307394B2
- example: Numerical Embodiment 3, TABLE-US-00003 in text.md
- type: telephoto lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 392.56
- f_number: 2.9
- half_field_deg: 3.15
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup
apparatus". It has 13 elements with spherical surfaces only. The focal length is 392.56 mm at f/2.9,
with a half field of 3.15 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 3.15 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 228.353 | 17.18 | 1.53172 / 48.8 | element 1 |
| 2 | -690.036 | 75 | air |  |
| 3 | 132.954 | 18.75 | 1.43387 / 95.1 | element 2 |
| 4 | -198.648 | 0.41 | air |  |
| 5 | -194.953 | 4.3 | 1.738 / 32.3 | element 3 |
| 6 | 159.944 | 0.4 | air |  |
| 7 | 76.884 | 14.26 | 1.43387 / 95.1 | element 4 |
| 8 | 395.372 | 18.31 | air |  |
| 9 | 54.395 | 5.42 | 1.92286 / 18.9 | element 5 |
| 10 | 72.984 | 3 | 1.85478 / 24.8 | element 6 |
| 11 | 42.257 | 13.64 | air |  |
| 12 | infinity | 49.72 | air | stop |
| 13 | 69.803 | 4.76 | 1.59522 / 67.7 | element 7 |
| 14 | 629.692 | 2 | air |  |
| 15 | 84.829 | 3.8 | 1.84666 / 23.8 | element 8 |
| 16 | -99.602 | 1.71 | 1.834 / 37.2 | element 9 |
| 17 | 39.209 | 3.21 | air |  |
| 18 | -125.839 | 1.63 | 1.883 / 40.8 | element 10 |
| 19 | 85.402 | 52.89 | air |  |
| 20 | 196.775 | 5.98 | 1.6134 / 44.3 | element 11 |
| 21 | -232.744 | 0.2 | air |  |
| 22 | 108.072 | 12.43 | 1.6134 / 44.3 | element 12 |
| 23 | -78.068 | 2.2 | 1.8081 / 22.8 | element 13 |
| 24 | -157.126 | 59.99 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 392.56 | mm | 1.57 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 59.99 | mm | 0.24 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 3.15 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
