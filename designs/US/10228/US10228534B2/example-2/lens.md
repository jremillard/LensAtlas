# Telephoto lens, 17 elements, 780 mm, f/5.8

- lens: US10228534B2/example-2
- source: US10228534B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: telephoto lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 780
- f_number: 5.8
- half_field_deg: 1.59
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Optical system and image pickup
apparatus including the same". It has 17 elements with spherical surfaces only. The focal length is
780 mm at f/5.8, with a half field of 1.59 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 1.59 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 304.232 | 11.77 | 1.59551 / 39.2 | element 1 |
| 2 | -3473.263 | 130 | air |  |
| 3 | 135.555 | 14.53 | 1.43387 / 95.1 | element 2 |
| 4 | -474.298 | 0.42 | air |  |
| 5 | -431.027 | 4 | 1.738 / 32.3 | element 3 |
| 6 | 247.15 | 3 | air |  |
| 7 | 88.485 | 12.33 | 1.43387 / 95.1 | element 4 |
| 8 | 462.085 | 1 | air |  |
| 9 | 73.802 | 4.5 | 1.65412 / 39.7 | element 5 |
| 10 | 57.758 | 35.94 | air |  |
| 11 | 249.332 | 8.55 | 1.80809 / 22.8 | element 6 |
| 12 | -145.324 | 2.6 | 1.85478 / 24.8 | element 7 |
| 13 | 149.847 | 54.41 | air |  |
| 14 | infinity | 6.99 | air | stop |
| 15 | 236.895 | 1.9 | 1.83481 / 42.7 | element 8 |
| 16 | 79.511 | 5.11 | 1.53775 / 74.7 | element 9 |
| 17 | -211.462 | 41.94 | air |  |
| 18 | 270.103 | 2.34 | 1.80518 / 25.4 | element 10 |
| 19 | -92.625 | 1.62 | 1.62299 / 58.2 | element 11 |
| 20 | 39.986 | 2.11 | air |  |
| 21 | -65.825 | 1.57 | 1.7725 / 49.6 | element 12 |
| 22 | 149.119 | 2.19 | air |  |
| 23 | 80.993 | 3.17 | 1.6398 / 34.5 | element 13 |
| 24 | -114.908 | 50.87 | air |  |
| 25 | -494.014 | 7.22 | 1.6727 / 32.1 | element 14 |
| 26 | -29.034 | 1.8 | 1.83481 / 42.7 | element 15 |
| 27 | 143.833 | 1.45 | air |  |
| 28 | 81.978 | 9.87 | 1.738 / 32.3 | element 16 |
| 29 | -38.887 | 1.8 | 1.92286 / 18.9 | element 17 |
| 30 | -74.668 | 65 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 780 | mm | 3.12 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 65 | mm | 0.39 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 1.59 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
