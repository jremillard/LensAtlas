# Telephoto lens, 15 elements, 489.05 mm, f/4.12

- lens: US10228534B2/example-5
- source: US10228534B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: telephoto lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 489.05
- f_number: 4.12
- half_field_deg: 2.53
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Optical system and image pickup
apparatus including the same". It has 15 elements with spherical surfaces only. The focal length is
489.05 mm at f/4.12, with a half field of 2.53 degrees.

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
| 1 | 256.651 | 12.3 | 1.53172 / 48.8 | element 1 |
| 2 | -898.293 | 100 | air |  |
| 3 | 123.678 | 14.23 | 1.43387 / 95.1 | element 2 |
| 4 | -250.852 | 0.3 | air |  |
| 5 | -236.67 | 3.5 | 1.738 / 32.3 | element 3 |
| 6 | 159.068 | 1 | air |  |
| 7 | 73.782 | 12.65 | 1.43387 / 95.1 | element 4 |
| 8 | 562.749 | 1 | air |  |
| 9 | 50.236 | 3.5 | 1.738 / 32.3 | element 5 |
| 10 | 44.936 | 47.2 | air |  |
| 11 | 81.633 | 7.02 | 1.80809 / 22.8 | element 6 |
| 12 | -345.17 | 2 | 1.90366 / 31.3 | element 7 |
| 13 | 59.571 | 12.67 | air |  |
| 14 | infinity | 24.67 | air | stop |
| 15 | 72.373 | 1.85 | 1.90366 / 31.3 | element 8 |
| 16 | 70.798 | 3.44 | 1.53775 / 74.7 | element 9 |
| 17 | 618.776 | 2 | air |  |
| 18 | 112.273 | 3.56 | 1.84666 / 23.8 | element 10 |
| 19 | -85.446 | 1.61 | 1.7725 / 49.6 | element 11 |
| 20 | 43.801 | 3.33 | air |  |
| 21 | -71.87 | 1.5 | 1.91082 / 35.3 | element 12 |
| 22 | 7154.26 | 12.83 | air |  |
| 23 | -86.248 | 2.42 | 1.6134 / 44.3 | element 13 |
| 24 | -66.648 | 20 | air |  |
| 25 | 134.333 | 8.24 | 1.673 / 38.1 | element 14 |
| 26 | -50.197 | 1.8 | 1.80809 / 22.8 | element 15 |
| 27 | -115.724 | 106.46 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 489.05 | mm | 1.96 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 106.46 | mm | 0.426 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 2.53 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
