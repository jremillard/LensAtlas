# Telephoto lens, 15 elements, 392 mm, f/2.92

- lens: US10228534B2/example-8
- source: US10228534B2
- example: Numerical Example 8, TABLE-US-00008 in text.md
- type: telephoto lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 392
- f_number: 2.92
- half_field_deg: 3.16
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Optical system and image pickup
apparatus including the same". It has 15 elements with spherical surfaces only. The focal length is
392 mm at f/2.92, with a half field of 3.16 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 3.16 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 385.526 | 13.44 | 1.51823 / 58.9 | element 1 |
| 2 | -571.729 | 77 | air |  |
| 3 | 138.51 | 20.2 | 1.43387 / 95.1 | element 2 |
| 4 | -239.954 | 0.88 | air |  |
| 5 | -236.997 | 4.45 | 1.72047 / 34.7 | element 3 |
| 6 | 413.62 | 1.96 | air |  |
| 7 | 89.685 | 13.98 | 1.497 / 81.5 | element 4 |
| 8 | 401.26 | 1 | air |  |
| 9 | 73.362 | 4 | 1.51633 / 64.1 | element 5 |
| 10 | 55.381 | 23.34 | air |  |
| 11 | 676.714 | 8.83 | 1.80809 / 22.8 | element 6 |
| 12 | -131.916 | 2.5 | 1.85025 / 30.1 | element 7 |
| 13 | 177.931 | 57.54 | air |  |
| 14 | infinity | 6.99 | air | stop |
| 15 | 389.162 | 1.9 | 1.83481 / 42.7 | element 8 |
| 16 | 50.248 | 10.2 | 1.59522 / 67.7 | element 9 |
| 17 | -104.244 | 21.3 | air |  |
| 18 | 62.38 | 4.41 | 1.80518 / 25.4 | element 10 |
| 19 | -125.782 | 1.62 | 1.62299 / 58.2 | element 11 |
| 20 | 29.348 | 4.45 | air |  |
| 21 | -76.872 | 1.5 | 1.7725 / 49.6 | element 12 |
| 22 | 90.429 | 3.4 | air |  |
| 23 | 62.033 | 5.17 | 1.738 / 32.3 | element 13 |
| 24 | -269.003 | 11.3 | air |  |
| 25 | 63.333 | 7.28 | 1.738 / 32.3 | element 14 |
| 26 | -65.54 | 1.5 | 1.92286 / 18.9 | element 15 |
| 27 | 179.797 | 60.88 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 392 | mm | 1.57 | printed | TABLE-US-00008 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 60.88 | mm | 0.244 | printed | TABLE-US-00008 or the text next to it |
| ih | image height of the chief ray, magnitude | 3.16 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
