# Telephoto lens, 16 elements, 294 mm, f/2.91

- lens: US10746974B2/embodiment-1
- source: US10746974B2
- example: Numerical Embodiment 1, TABLE-US-00001 in text.md
- type: telephoto lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 294
- f_number: 2.91
- half_field_deg: 4.21
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by CANON KABUSHIKI KAISHA from the patent "Optical system and imaging apparatus
including the same". It has 16 elements with spherical surfaces only. The focal length is 294 mm at
f/2.91, with a half field of 4.21 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 4.21 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 148.115 | 10.72 | 1.53775 / 74.7 | element 1 |
| 2 | 1742.774 | 94.09 | air |  |
| 3 | 58.521 | 10.89 | 1.437 / 95.1 | element 2 |
| 4 | 360.466 | 1.47 | air |  |
| 5 | -10837.934 | 1.2 | 1.834 / 37.34 | element 3 |
| 6 | 65.782 | 0.2 | air |  |
| 7 | 54.916 | 9.6 | 1.437 / 95.1 | element 4 |
| 8 | 314.968 | 5.14 | air |  |
| 9 | 75.027 | 3.6 | 1.89286 / 20.36 | element 5 |
| 10 | 116.711 | 0.15 | air |  |
| 11 | 43.149 | 1.4 | 1.83481 / 42.74 | element 6 |
| 12 | 28.266 | 10.81 | 1.43875 / 94.66 | element 7 |
| 13 | 118.02 | 5.24 | air |  |
| 14 | infinity | 3.7 | air | stop |
| 15 | 305.965 | 1.2 | 1.603 / 65.44 | element 8 |
| 16 | 43.554 | 14.06 | air |  |
| 17 | 108.935 | 1.2 | 1.89286 / 20.36 | element 9 |
| 18 | 57.999 | 4.12 | 1.497 / 81.54 | element 10 |
| 19 | -176.044 | 4.42 | air |  |
| 20 | 80.957 | 3.88 | 1.85025 / 30.05 | element 11 |
| 21 | -63.793 | 1.2 | 1.62299 / 58.16 | element 12 |
| 22 | 28.277 | 4.89 | air |  |
| 23 | -48.817 | 1.2 | 1.7725 / 49.6 | element 13 |
| 24 | 97.543 | 3.71 | air |  |
| 25 | 91.588 | 3.07 | 1.69895 / 30.13 | element 14 |
| 26 | -97.081 | 7.12 | air |  |
| 27 | 55.208 | 1.2 | 1.94595 / 17.98 | element 15 |
| 28 | 38.877 | 5.66 | 1.66565 / 35.64 | element 16 |
| 29 | 1625.39 | 3 | air |  |
| 30 | infinity | 2.2 | 1.51633 / 64.14 |  |
| 31 | infinity | 59.46 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 294 | mm | 1.18 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 63.92 | mm | 0.256 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 4.21 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
