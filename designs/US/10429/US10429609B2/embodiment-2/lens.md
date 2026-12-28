# Telephoto lens, 16 elements, 292.46 mm, f/2.9

- lens: US10429609B2/embodiment-2
- source: US10429609B2
- example: Numerical Embodiment 2, TABLE-US-00002 in text.md
- type: telephoto lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 292.46
- f_number: 2.9
- half_field_deg: 4.23
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Optical system and image pickup
apparatus including the same". It has 16 elements with spherical surfaces only. The focal length is
292.46 mm at f/2.9, with a half field of 4.23 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 4.23 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 99.464 | 14.87 | 1.5927 / 35.3 | element 1 |
| 2 | 456.909 | 64.58 | air |  |
| 3 | 80.681 | 11.9 | 1.43387 / 95.1 | element 2 |
| 4 | -167.967 | 0.15 | air |  |
| 5 | -166.869 | 2.3 | 1.85478 / 24.8 | element 3 |
| 6 | 51.072 | 0.15 | air |  |
| 7 | 50.726 | 11.6 | 1.43387 / 95.1 | element 4 |
| 8 | -770.506 | 10.68 | air |  |
| 9 | 59.715 | 3.81 | 1.89286 / 20.4 | element 5 |
| 10 | 74.063 | 8.36 | air |  |
| 11 | 58.185 | 2 | 1.65412 / 39.7 | element 6 |
| 12 | 45.596 | 1.04 | air |  |
| 13 | 51.918 | 6.42 | 1.90366 / 31.3 | element 7 |
| 14 | 206.154 | 3 | air |  |
| 15 | infinity | 2.91 | air | stop |
| 16 | 2015.159 | 1.9 | 1.91082 / 35.3 | element 8 |
| 17 | 32.641 | 3.5 | 1.84666 / 23.8 | element 9 |
| 18 | 43.038 | 17.66 | air |  |
| 19 | 64.61 | 5.62 | 1.497 / 81.5 | element 10 |
| 20 | -78.046 | 1 | air |  |
| 21 | 469.814 | 3.84 | 1.85478 / 24.8 | element 11 |
| 22 | -64.21 | 1.5 | 1.60311 / 60.6 | element 12 |
| 23 | 33.512 | 7.59 | air |  |
| 24 | -47.827 | 1.5 | 1.60311 / 60.6 | element 13 |
| 25 | 93.98 | 2.8 | air |  |
| 26 | 77.014 | 6.4 | 1.59551 / 39.2 | element 14 |
| 27 | -82.425 | 0.42 | air |  |
| 28 | 108.793 | 10.03 | 1.85478 / 24.8 | element 15 |
| 29 | -32.591 | 2 | 1.89286 / 20 | element 16 |
| 30 | 1236.437 | 0.19 | air |  |
| 31 | infinity | 2.2 | 1.51633 / 64.1 |  |
| 32 | infinity | 62.03 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 292.46 | mm | 1.17 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 62.03 | mm | 0.248 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 4.23 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
