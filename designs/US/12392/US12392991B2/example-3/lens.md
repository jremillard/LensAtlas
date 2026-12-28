# Telephoto lens, 16 elements, 131 mm, f/1.85

- lens: US12392991B2/example-3
- source: US12392991B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: telephoto lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 131
- f_number: 1.85
- half_field_deg: 9.38
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup
apparatus having the same". It has 16 elements with spherical surfaces only. The focal length is 131
mm at f/1.85, with a half field of 9.38 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 9.38 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 94.549 | 5.77 | 1.92286 / 20.9 | element 1 |
| 2 | 195.625 | 0.2 | air |  |
| 3 | 60.642 | 10.59 | 1.497 / 81.5 | element 2 |
| 4 | 341.785 | 0.2 | air |  |
| 5 | 49.687 | 10.32 | 1.497 / 81.5 | element 3 |
| 6 | 240.913 | 2.5 | 1.77047 / 29.7 | element 4 |
| 7 | 34.682 | 3.19 | air |  |
| 8 | 47.542 | 10.5 | 1.497 / 81.5 | element 5 |
| 9 | -109.842 | 2 | 1.95375 / 32.3 | element 6 |
| 10 | -479.909 | 3.5 | air |  |
| 11 | infinity | 3.05 | air | stop |
| 12 | -925.883 | 1.6 | 1.59349 / 67 | element 7 |
| 13 | 38.997 | 22.18 | air |  |
| 14 | 124.81 | 1.3 | 1.8081 / 22.8 | element 8 |
| 15 | 27.897 | 6.15 | 1.883 / 40.8 | element 9 |
| 16 | -553.811 | 2 | air |  |
| 17 | 195.915 | 3.98 | 1.8081 / 22.8 | element 10 |
| 18 | -46.407 | 1.2 | 1.72342 / 38 | element 11 |
| 19 | 39.388 | 2.84 | air |  |
| 20 | -800.989 | 1.25 | 1.84666 / 23.8 | element 12 |
| 21 | 94.152 | 2 | air |  |
| 22 | 38.004 | 9.78 | 1.56384 / 60.7 | element 13 |
| 23 | -65.608 | 7.6 | air |  |
| 24 | -50.619 | 1.65 | 1.48749 / 70.2 | element 14 |
| 25 | 62.722 | 0.2 | air |  |
| 26 | 47.145 | 7.54 | 1.8081 / 22.8 | element 15 |
| 27 | -114.41 | 7.29 | air |  |
| 28 | -35.06 | 2.98 | 1.90366 / 31.3 | element 16 |
| 29 | -70.011 | 12.25 | air |  |
| 30 | infinity | 1.5 | 1.51633 / 64.1 |  |
| 31 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 131 | mm | 0.524 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 13.64 | mm | 0.0655 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 9.38 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
