# Telephoto lens, 17 elements, 490 mm, f/4

- lens: US11150466B2/example-2
- source: US11150466B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: telephoto lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 490
- f_number: 4
- half_field_deg: 2.53
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by CANON KABUSHIKI KAISHA from the patent "Optical system and imaging apparatus
including the same". It has 17 elements with spherical surfaces only. The focal length is 490 mm at
f/4, with a half field of 2.53 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 2.53 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 198.887 | 12.42 | 1.618 / 63.4 | element 1 |
| 2 | 2935.195 | 69.51 | air |  |
| 3 | 132.429 | 16.99 | 1.437 / 95.1 | element 2 |
| 4 | -230.16 | 2.49 | 1.713 / 53.87 | element 3 |
| 5 | 191.704 | 1.69 | air |  |
| 6 | 92.135 | 14.23 | 1.437 / 95.1 | element 4 |
| 7 | -1701.379 | 28.83 | air |  |
| 8 | 112.729 | 2.8 | 1.79952 / 42.22 | element 5 |
| 9 | 39.967 | 12.26 | 1.437 / 95.1 | element 6 |
| 10 | 102.785 | 47.44 | air |  |
| 11 | -103.357 | 2.4 | 1.6779 / 55.34 | element 7 |
| 12 | 90.91 | 3.8 | 1.89286 / 20.36 | element 8 |
| 13 | 282.493 | 6.2 | air |  |
| 14 | infinity | 34.87 | air | stop |
| 15 | 68.655 | 2.2 | 1.72 / 41.98 | element 9 |
| 16 | 46.688 | 7.52 | 1.497 / 81.54 | element 10 |
| 17 | -132.372 | 7.48 | air |  |
| 18 | 60.893 | 6.41 | 1.883 / 40.76 | element 11 |
| 19 | -128.889 | 2 | 1.59522 / 67.74 | element 12 |
| 20 | 29.059 | 5.24 | air |  |
| 21 | -64.743 | 2 | 1.713 / 53.87 | element 13 |
| 22 | 544.729 | 7.64 | air |  |
| 23 | 126.785 | 8.62 | 1.59551 / 39.24 | element 14 |
| 24 | -28.785 | 1.8 | 1.84666 / 23.88 | element 15 |
| 25 | -49.89 | 30.04 | air |  |
| 26 | -45.013 | 1.8 | 1.8322 / 40.1 | element 16 |
| 27 | 410.829 | 8.28 | air |  |
| 28 | 133.782 | 9.81 | 1.51742 / 52.43 | element 17 |
| 29 | -50.319 | 38.46 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 490 | mm | 1.96 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 2.53 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
