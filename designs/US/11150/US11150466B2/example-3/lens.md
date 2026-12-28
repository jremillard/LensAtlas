# Telephoto lens, 17 elements, 588 mm, f/4

- lens: US11150466B2/example-3
- source: US11150466B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: telephoto lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 588
- f_number: 4
- half_field_deg: 2.11
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by CANON KABUSHIKI KAISHA from the patent "Optical system and imaging apparatus
including the same". It has 17 elements with spherical surfaces only. The focal length is 588 mm at
f/4, with a half field of 2.11 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 2.11 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 173.681 | 16.88 | 1.618 / 63.4 | element 1 |
| 2 | 923.66 | 93.24 | air |  |
| 3 | 119.951 | 18.07 | 1.437 / 95.1 | element 2 |
| 4 | -336.93 | 2 | 1.72 / 43.69 | element 3 |
| 5 | 107.34 | 1.87 | air |  |
| 6 | 72.603 | 17.12 | 1.437 / 95.1 | element 4 |
| 7 | 750.579 | 13.88 | air |  |
| 8 | 183.029 | 4.2 | 1.713 / 53.87 | element 5 |
| 9 | 60.039 | 11.9 | 1.437 / 95.1 | element 6 |
| 10 | 139.315 | 57.16 | air |  |
| 11 | -55.827 | 3.2 | 1.7725 / 49.6 | element 7 |
| 12 | -646.205 | 4.55 | 1.89286 / 20.36 | element 8 |
| 13 | -117.279 | 7.47 | air |  |
| 14 | infinity | 42.28 | air | stop |
| 15 | 80.702 | 3 | 1.72 / 43.69 | element 9 |
| 16 | 50.803 | 10.01 | 1.497 / 81.54 | element 10 |
| 17 | -161.109 | 8.71 | air |  |
| 18 | 57.865 | 6.8 | 1.883 / 40.76 | element 11 |
| 19 | -277.315 | 3 | 1.59522 / 67.74 | element 12 |
| 20 | 39.167 | 5.46 | air |  |
| 21 | -130.158 | 2.5 | 1.83481 / 42.73 | element 13 |
| 22 | 106.719 | 35.33 | air |  |
| 23 | 208.59 | 7.64 | 1.60342 / 38.03 | element 14 |
| 24 | -51.727 | 2.5 | 1.89286 / 20.36 | element 15 |
| 25 | -80.577 | 40.07 | air |  |
| 26 | -56.729 | 2.5 | 1.83481 / 42.73 | element 16 |
| 27 | -389.119 | 9.98 | air |  |
| 28 | 122.996 | 7.29 | 1.51742 / 52.43 | element 17 |
| 29 | -103.071 | 41.71 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 588 | mm | 2.35 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 2.11 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
