# Camera lens, 11 elements, 71.09 mm, f/1.86

- lens: US11307382B2/example-5
- source: US11307382B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 71.09
- f_number: 1.86
- half_field_deg: 16.93
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup apparatus
including the same". It has 11 elements with spherical surfaces only. The focal length is 71.09 mm
at f/1.86, with a half field of 16.93 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 16.93 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.307 | 4.81 | 1.58718 / 69 | element 1 |
| 2 | 2917.36 | 0.15 | air |  |
| 3 | 37.731 | 4.94 | 1.69213 / 58 | element 2 |
| 4 | 95.607 | 8.7 | air |  |
| 5 | -272.228 | 1.2 | 1.71526 / 29.2 | element 3 |
| 6 | 30.833 | 9.29 | air |  |
| 7 | infinity | 4 | air | stop |
| 8 | 71.548 | 3.52 | 1.77456 / 49.4 | element 4 |
| 9 | -93.145 | 2.5 | air |  |
| 10 | -141.581 | 2.85 | 1.92286 / 20.9 | element 5 |
| 11 | -35.153 | 1 | 1.72051 / 36.1 | element 6 |
| 12 | 35.617 | 2.27 | air |  |
| 13 | 34.846 | 8.2 | 1.88165 / 37.7 | element 7 |
| 14 | -43.732 | -0.03 | air |  |
| 15 | -45.039 | 1.6 | 1.74258 / 27.9 | element 8 |
| 16 | 18 | 11.98 | 1.66976 / 32.3 | element 9 |
| 17 | 89.462 | 7 | air |  |
| 18 | -24.504 | 1.6 | 1.80803 / 22.8 | element 10 |
| 19 | -47.02 | 0.15 | air |  |
| 20 | 133.582 | 3.73 | 1.98464 / 28 | element 11 |
| 21 | -195.679 | 13.028209 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 71.09 | mm | 0.284 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 13.04 | mm | 0.0522 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 16.93 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
