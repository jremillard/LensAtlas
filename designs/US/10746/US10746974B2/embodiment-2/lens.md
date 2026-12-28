# Telephoto lens, 16 elements, 294 mm, f/2.91

- lens: US10746974B2/embodiment-2
- source: US10746974B2
- example: Numerical Embodiment 2, TABLE-US-00002 in text.md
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
| 1 | 144.139 | 12.48 | 1.48749 / 70.45 | element 1 |
| 2 | -3771.86 | 84.48 | air |  |
| 3 | 56.164 | 11.09 | 1.437 / 95.1 | element 2 |
| 4 | 267.808 | 1.98 | air |  |
| 5 | -15519.574 | 1.2 | 1.834 / 37.16 | element 3 |
| 6 | 65.249 | 0.2 | air |  |
| 7 | 55.105 | 10.07 | 1.437 / 95.1 | element 4 |
| 8 | 396.078 | 7.78 | air |  |
| 9 | 74.458 | 3.45 | 1.89286 / 20.36 | element 5 |
| 10 | 120.436 | 0.15 | air |  |
| 11 | 43.412 | 1.4 | 1.83481 / 42.74 | element 6 |
| 12 | 27.736 | 10.63 | 1.437 / 95.1 | element 7 |
| 13 | 117.105 | 4.77 | air |  |
| 14 | infinity | 3.39 | air | stop |
| 15 | 538.862 | 1.2 | 1.603 / 65.44 | element 8 |
| 16 | 44.66 | 13.42 | air |  |
| 17 | 111.499 | 1.2 | 1.89286 / 20.36 | element 9 |
| 18 | 57.899 | 4.21 | 1.497 / 81.54 | element 10 |
| 19 | -154.116 | 5.37 | air |  |
| 20 | 98.637 | 3.84 | 1.85025 / 30.05 | element 11 |
| 21 | -59.68 | 1.2 | 1.62299 / 58.16 | element 12 |
| 22 | 30.718 | 4.16 | air |  |
| 23 | -47.743 | 1.2 | 1.7725 / 49.6 | element 13 |
| 24 | 96.745 | 4.65 | air |  |
| 25 | 94.086 | 3.73 | 1.69895 / 30.13 | element 14 |
| 26 | -79.597 | 15 | air |  |
| 27 | 56.16 | 1.2 | 1.94595 / 17.98 | element 15 |
| 28 | 38.997 | 6.67 | 1.66565 / 35.64 | element 16 |
| 29 | 487.453 | 5.25 | air |  |
| 30 | infinity | 2.2 | 1.51633 / 64.14 |  |
| 31 | infinity | 50.2 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 294 | mm | 1.18 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 56.9 | mm | 0.228 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 4.21 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
