# Camera lens, 15 elements, 87.51 mm, f/2.92

- lens: US11467385B2/example-5
- source: US11467385B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: camera lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 87.51
- f_number: 2.92
- half_field_deg: 13.89
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and imaging apparatus
including the same". It has 15 elements with spherical surfaces only. The focal length is 87.51 mm
at f/2.92, with a half field of 13.89 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 13.89 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 237.159 | 3.97 | 1.59522 / 67.7 | element 1 |
| 2 | -138.265 | 0.14 | air |  |
| 3 | 70.172 | 4.92 | 1.59522 / 67.7 | element 2 |
| 4 | -213.463 | 1.27 | air |  |
| 5 | -136.032 | 1.19 | 1.8081 / 22.8 | element 3 |
| 6 | 184.319 | 0.19 | air |  |
| 7 | 31.946 | 4.06 | 1.8081 / 22.8 | element 4 |
| 8 | 26.285 | 1.23 | air |  |
| 9 | 33.957 | 4.15 | 1.59522 / 67.7 | element 5 |
| 10 | 2307.01 | 0.94 | air |  |
| 11 | -309.389 | 0.99 | 1.883 / 40.8 | element 6 |
| 12 | 31.039 | 5.19 | air |  |
| 13 | -63.445 | 0.84 | 1.76385 / 48.5 | element 7 |
| 14 | 42.029 | 3.79 | 1.8081 / 22.8 | element 8 |
| 15 | -93.464 | 31.4 | air |  |
| 16 | infinity | 3 | air | stop |
| 17 | 925.313 | 5.66 | 1.48749 / 70.2 | element 9 |
| 18 | -36.874 | 3.01 | air |  |
| 19 | 42.04 | 5.55 | 1.6516 / 58.5 | element 10 |
| 20 | -70.827 | 1.1 | 1.963 / 24.1 | element 11 |
| 21 | -144.265 | 1.74 | air |  |
| 22 | -42.225 | 1.13 | 1.734 / 51.5 | element 12 |
| 23 | 61.187 | 7.78 | air |  |
| 24 | 1917.613 | 4.8 | 1.76385 / 48.5 | element 13 |
| 25 | -36.897 | 27.29 | air |  |
| 26 | -50.032 | 4 | 2.00069 / 25.5 | element 14 |
| 27 | 124.454 | 0.02 | air |  |
| 28 | 110.649 | 4.55 | 1.48749 / 70.2 | element 15 |
| 29 | -254.409 | 21.52 | air |  |
| 30 | infinity | 1.5 | 1.51633 / 64.1 |  |
| 31 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 87.51 | mm | 0.35 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 23.01 | mm | 0.092 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 13.89 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
