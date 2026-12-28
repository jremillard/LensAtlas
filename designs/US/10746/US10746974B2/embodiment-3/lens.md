# Telephoto lens, 16 elements, 392 mm, f/2.9

- lens: US10746974B2/embodiment-3
- source: US10746974B2
- example: Numerical Embodiment 3, TABLE-US-00003 in text.md
- type: telephoto lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 392
- f_number: 2.9
- half_field_deg: 3.16
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by CANON KABUSHIKI KAISHA from the patent "Optical system and imaging apparatus
including the same". It has 16 elements with spherical surfaces only. The focal length is 392 mm at
f/2.9, with a half field of 3.16 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 3.16 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 148.621 | 17.1 | 1.497 / 81.54 | element 1 |
| 2 | 1138.319 | 123.64 | air |  |
| 3 | 109.632 | 14.66 | 1.437 / 95.1 | element 2 |
| 4 | -189.75 | 0.17 | air |  |
| 5 | -182.545 | 1.5 | 1.8061 / 33.27 | element 3 |
| 6 | 119.511 | 2.32 | air |  |
| 7 | 111.412 | 7.7 | 1.437 / 95.1 | element 4 |
| 8 | infinity | 16.58 | air |  |
| 9 | 68.556 | 5.05 | 1.89286 / 20.36 | element 5 |
| 10 | 121.351 | 1.66 | air |  |
| 11 | 68.864 | 2 | 1.834 / 37.16 | element 6 |
| 12 | 39.664 | 10.51 | 1.437 / 95.1 | element 7 |
| 13 | 133.146 | 6.92 | air |  |
| 14 | infinity | 5 | air | stop |
| 15 | -523.636 | 1.6 | 1.618 / 63.4 | element 8 |
| 16 | 63.654 | 37.38 | air |  |
| 17 | 122.478 | 1.4 | 1.89286 / 20.36 | element 9 |
| 18 | 76.313 | 6.79 | 1.51742 / 52.43 | element 10 |
| 19 | -91.427 | 1 | air |  |
| 20 | 96.309 | 4.44 | 1.8061 / 33.27 | element 11 |
| 21 | -140.978 | 1.2 | 1.53775 / 74.7 | element 12 |
| 22 | 37.054 | 5.21 | air |  |
| 23 | -94.207 | 1.2 | 1.72916 / 54.68 | element 13 |
| 24 | 70.291 | 3.83 | air |  |
| 25 | 150.127 | 5.11 | 1.65412 / 39.68 | element 14 |
| 26 | -379.585 | 6.25 | air |  |
| 27 | 66.985 | 9.67 | 1.72047 / 34.71 | element 15 |
| 28 | -75.079 | 1.5 | 1.8081 / 22.76 | element 16 |
| 29 | 38384.468 | 3 | air |  |
| 30 | infinity | 2.2 | 1.51633 / 64.14 |  |
| 31 | infinity | 65.42 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 392 | mm | 1.57 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 69.88 | mm | 0.28 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 3.16 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
