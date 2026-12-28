# Telephoto lens, 16 elements, 588 mm, f/4.12

- lens: US10746974B2/embodiment-5
- source: US10746974B2
- example: Numerical Embodiment 5, TABLE-US-00005 in text.md
- type: telephoto lens
- elements: 16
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

A telephoto lens by CANON KABUSHIKI KAISHA from the patent "Optical system and imaging apparatus
including the same". It has 16 elements with spherical surfaces only. The focal length is 588 mm at
f/4.12, with a half field of 2.11 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 2.11 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 222.557 | 15.51 | 1.437 / 95.1 | element 1 |
| 2 | -3824.156 | 175.33 | air |  |
| 3 | 134.212 | 14.56 | 1.437 / 95.1 | element 2 |
| 4 | -221.492 | 1.6 | 1.834 / 37.34 | element 3 |
| 5 | 227.294 | 0.15 | air |  |
| 6 | 89.69 | 10.58 | 1.437 / 95.1 | element 4 |
| 7 | 390.632 | 45.04 | air |  |
| 8 | 72.359 | 4.31 | 1.84666 / 23.88 | element 5 |
| 9 | 120.365 | 0.15 | air |  |
| 10 | 94.171 | 2 | 1.8042 / 46.5 | element 6 |
| 11 | 39.335 | 9.66 | 1.437 / 95.1 | element 7 |
| 12 | 224.353 | 6.34 | air |  |
| 13 | infinity | 3.46 | air | stop |
| 14 | 424.882 | 1.6 | 1.59349 / 67 | element 8 |
| 15 | 61.828 | 36.05 | air |  |
| 16 | 235.251 | 1.5 | 1.89286 / 20.36 | element 9 |
| 17 | 45.626 | 5.13 | 1.738 / 32.26 | element 10 |
| 18 | -271.653 | 1 | air |  |
| 19 | 76.505 | 3.93 | 1.80518 / 25.46 | element 11 |
| 20 | -115.862 | 1.3 | 1.59349 / 67 | element 12 |
| 21 | 42.193 | 4.09 | air |  |
| 22 | -98.62 | 1.3 | 1.816 / 46.62 | element 13 |
| 23 | 88.001 | 3.82 | air |  |
| 24 | 71.537 | 2.98 | 1.85478 / 24.8 | element 14 |
| 25 | -1313.72 | 45.91 | air |  |
| 26 | 91.008 | 9.19 | 1.66565 / 35.64 | element 15 |
| 27 | -79.552 | 1.5 | 1.89286 / 20.36 | element 16 |
| 28 | 286.749 | 5 | air |  |
| 29 | infinity | 2.2 | 1.51633 / 64.14 |  |
| 30 | infinity | 60.35 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 588 | mm | 2.35 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 66.8 | mm | 0.294 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 2.11 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
