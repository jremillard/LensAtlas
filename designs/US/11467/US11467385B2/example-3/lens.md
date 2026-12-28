# Camera lens, 15 elements, 87.55 mm, f/2.92

- lens: US11467385B2/example-3
- source: US11467385B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 87.55
- f_number: 2.92
- half_field_deg: 13.88
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and imaging apparatus
including the same". It has 15 elements with spherical surfaces only. The focal length is 87.55 mm
at f/2.92, with a half field of 13.88 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 13.88 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 114.017 | 4.02 | 1.83481 / 42.7 | element 1 |
| 2 | -129.357 | 1.22 | air |  |
| 3 | 41.49 | 4.73 | 1.43875 / 94.9 | element 2 |
| 4 | -152.883 | 0.63 | air |  |
| 5 | -91.942 | 0.7 | 1.963 / 24.1 | element 3 |
| 6 | 120.327 | 0.19 | air |  |
| 7 | 33.297 | 4 | 1.43875 / 94.9 | element 4 |
| 8 | -220.67 | 0.26 | air |  |
| 9 | -1358.413 | 0.98 | 1.755 / 52.3 | element 5 |
| 10 | 23.285 | 3.61 | air |  |
| 11 | -227.223 | 0.99 | 1.6393 / 44.9 | element 6 |
| 12 | 23.18 | 3.58 | 1.85896 / 22.7 | element 7 |
| 13 | 106.679 | 13.83 | air |  |
| 14 | infinity | 0.48 | air |  |
| 15 | infinity | 25.22 | air | stop |
| 16 | 75.913 | 5.01 | 1.497 / 81.5 | element 8 |
| 17 | -49.042 | 0.04 | air |  |
| 18 | 44.446 | 6.98 | 1.497 / 81.5 | element 9 |
| 19 | -38.982 | 1.6 | 1.62004 / 36.3 | element 10 |
| 20 | -169.95 | 7.91 | air |  |
| 21 | 111.697 | 2.72 | 1.755 / 52.3 | element 11 |
| 22 | 23.318 | 3.03 | air |  |
| 23 | 32.386 | 6.14 | 2.001 / 29.1 | element 12 |
| 24 | 125.586 | 1.3 | 1.8081 / 22.8 | element 13 |
| 25 | 34.64 | 7.32 | air |  |
| 26 | -25.35 | 1.2 | 1.59282 / 68.6 | element 14 |
| 27 | -266.543 | 0.51 | air |  |
| 28 | 51.36 | 8.18 | 1.497 / 81.5 | element 15 |
| 29 | -75.306 | 25.12 | air |  |
| 30 | infinity | 1.5 | 1.51633 / 64.1 |  |
| 31 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 87.55 | mm | 0.35 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 26.49 | mm | 0.106 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 13.88 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
