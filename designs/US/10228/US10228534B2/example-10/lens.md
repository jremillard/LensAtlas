# Telephoto lens, 15 elements, 292.52 mm, f/2.9

- lens: US10228534B2/example-10
- source: US10228534B2
- example: Numerical Example 10, TABLE-US-00010 in text.md
- type: telephoto lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 292.52
- f_number: 2.9
- half_field_deg: 4.23
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Optical system and image pickup
apparatus including the same". It has 15 elements with spherical surfaces only. The focal length is
292.52 mm at f/2.9, with a half field of 4.23 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 4.23 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 294.571 | 10.93 | 1.5927 / 35.3 | element 1 |
| 2 | -427.284 | 50 | air |  |
| 3 | 87.155 | 16.09 | 1.43387 / 95.1 | element 2 |
| 4 | -250.471 | 0.2 | air |  |
| 5 | -248.732 | 3.3 | 1.85478 / 24.8 | element 3 |
| 6 | 245.249 | 0.3 | air |  |
| 7 | 57.005 | 12.25 | 1.43387 / 95.1 | element 4 |
| 8 | 208.094 | 0.5 | air |  |
| 9 | 48.647 | 4.5 | 1.85478 / 24.8 | element 5 |
| 10 | 39.822 | 34.21 | air |  |
| 11 | 110.427 | 4.43 | 1.92286 / 18.9 | element 6 |
| 12 | -234.759 | 1.5 | 1.91082 / 35.3 | element 7 |
| 13 | 45.695 | 5.31 | air |  |
| 14 | infinity | 16.44 | air | stop |
| 15 | 48.513 | 6.4 | 1.59522 / 67.7 | element 8 |
| 16 | -47.434 | 1.7 | 1.72916 / 54.7 | element 9 |
| 17 | -203.76 | 1.99 | air |  |
| 18 | 118.337 | 4.05 | 1.84666 / 23.9 | element 10 |
| 19 | -53.903 | 1.5 | 1.7725 / 49.6 | element 11 |
| 20 | 34.01 | 3.73 | air |  |
| 21 | -53.303 | 1.5 | 1.8061 / 40.9 | element 12 |
| 22 | 148.382 | 15.17 | air |  |
| 23 | 580.743 | 4.75 | 1.51742 / 52.4 | element 13 |
| 24 | -79.778 | 0.2 | air |  |
| 25 | 79.802 | 10.01 | 1.65412 / 39.7 | element 14 |
| 26 | -47.847 | 1.8 | 1.92286 / 18.9 | element 15 |
| 27 | -95.313 | 60.48 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 292.52 | mm | 1.17 | printed | TABLE-US-00010 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 60.48 | mm | 0.242 | printed | TABLE-US-00010 or the text next to it |
| ih | image height of the chief ray, magnitude | 4.23 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
