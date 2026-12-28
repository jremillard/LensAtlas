# Telephoto lens, 15 elements, 392.57 mm, f/2.9

- lens: US10228534B2/example-7
- source: US10228534B2
- example: Numerical Example 7, TABLE-US-00007 in text.md
- type: telephoto lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 392.57
- f_number: 2.9
- half_field_deg: 3.15
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Optical system and image pickup
apparatus including the same". It has 15 elements with spherical surfaces only. The focal length is
392.57 mm at f/2.9, with a half field of 3.15 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 3.15 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 272.017 | 15.63 | 1.53172 / 48.8 | element 1 |
| 2 | -661.466 | 75 | air |  |
| 3 | 161.777 | 18.72 | 1.43387 / 95.1 | element 2 |
| 4 | -196.205 | 0.2 | air |  |
| 5 | -199.53 | 4.3 | 1.738 / 32.3 | element 3 |
| 6 | 281.165 | 0.5 | air |  |
| 7 | 92.859 | 12.89 | 1.43387 / 95.1 | element 4 |
| 8 | 395.372 | 50 | air |  |
| 9 | 91.563 | 6.68 | 1.92286 / 18.9 | element 5 |
| 10 | 21270.468 | 1.8 | 1.85478 / 24.8 | element 6 |
| 11 | 53.19 | 17.97 | air |  |
| 12 | infinity | 34.43 | air | stop |
| 13 | 72.592 | 5.63 | 1.59522 / 67.7 | element 7 |
| 14 | -269.274 | 1.7 | 1.51633 / 64.1 | element 8 |
| 15 | 189.489 | 7.36 | air |  |
| 16 | 133.885 | 4.62 | 1.84666 / 23.8 | element 9 |
| 17 | -109.073 | 1.71 | 1.6516 / 58.5 | element 10 |
| 18 | 41.354 | 3.05 | air |  |
| 19 | -76.188 | 1.63 | 1.883 / 40.8 | element 11 |
| 20 | 142.443 | 11.01 | air |  |
| 21 | 523.344 | 5.91 | 1.6134 / 44.3 | element 12 |
| 22 | -41.876 | 2 | 1.69895 / 30.1 | element 13 |
| 23 | -87.849 | 17.3 | air |  |
| 24 | 86.521 | 9.2 | 1.6134 / 44.3 | element 14 |
| 25 | -70.765 | 1.91 | 1.80809 / 22.8 | element 15 |
| 26 | -141.307 | 60 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 392.57 | mm | 1.57 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 60 | mm | 0.24 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 3.15 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
