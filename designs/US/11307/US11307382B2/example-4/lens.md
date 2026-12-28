# Camera lens, 13 elements, 98.5 mm, f/2.05

- lens: US11307382B2/example-4
- source: US11307382B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 98.5
- f_number: 2.05
- half_field_deg: 12.39
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup apparatus
including the same". It has 13 elements with spherical surfaces only. The focal length is 98.5 mm at
f/2.05, with a half field of 12.39 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.39 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 83.142 | 3.99 | 1.59349 / 67 | element 1 |
| 2 | 247.758 | 0.15 | air |  |
| 3 | 38.802 | 7.8 | 1.497 / 81.5 | element 2 |
| 4 | 154.819 | 0.15 | air |  |
| 5 | 35.816 | 4.97 | 1.497 / 81.5 | element 3 |
| 6 | 64.596 | 8.78 | air |  |
| 7 | 149.262 | 1.2 | 1.73887 / 28.1 | element 4 |
| 8 | 24.692 | 12.33 | air |  |
| 9 | infinity | 4 | air | stop |
| 10 | 56.184 | 2.27 | 1.95772 / 31.6 | element 5 |
| 11 | 205.265 | 2.5 | air |  |
| 12 | -182.428 | 3.16 | 1.92286 / 20.9 | element 6 |
| 13 | -31.805 | 1 | 1.77541 / 35.8 | element 7 |
| 14 | 35.974 | 2.59 | air |  |
| 15 | 38.749 | 5.8 | 1.8063 / 46.3 | element 8 |
| 16 | -54.922 | 1.6 | 1.84697 / 23.8 | element 9 |
| 17 | -113.085 | 0.15 | air |  |
| 18 | 2339.654 | 2 | 1.61636 / 43.1 | element 10 |
| 19 | 22.222 | 6.01 | 1.51608 / 53.6 | element 11 |
| 20 | 89.421 | 4.59 | air |  |
| 21 | -32.428 | 1.6 | 1.92297 / 20.9 | element 12 |
| 22 | -47.782 | 0.15 | air |  |
| 23 | 171.14 | 2.42 | 2.00103 / 29.1 | element 13 |
| 24 | -486.41 | 24.986951 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 98.5 | mm | 0.394 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 25 | mm | 0.1 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 12.39 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
