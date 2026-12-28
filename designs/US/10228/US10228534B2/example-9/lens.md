# Telephoto lens, 15 elements, 392.57 mm, f/2.9

- lens: US10228534B2/example-9
- source: US10228534B2
- example: Numerical Example 9, TABLE-US-00009 in text.md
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
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 3.15 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 253.206 | 15.7 | 1.53172 / 48.8 | element 1 |
| 2 | -794.645 | 80 | air |  |
| 3 | 120.312 | 19.13 | 1.43387 / 95.1 | element 2 |
| 4 | -255.664 | 0.27 | air |  |
| 5 | -251.994 | 4.3 | 1.738 / 32.3 | element 3 |
| 6 | 185.815 | 2 | air |  |
| 7 | 78.093 | 14.41 | 1.43387 / 95.1 | element 4 |
| 8 | 395.372 | 1 | air |  |
| 9 | 65.333 | 5 | 1.738 / 32.3 | element 5 |
| 10 | 52.898 | 55.75 | air |  |
| 11 | 131.577 | 5.85 | 1.92286 / 18.9 | element 6 |
| 12 | -173.016 | 1.8 | 2.001 / 29.1 | element 7 |
| 13 | 79.693 | 5.11 | air |  |
| 14 | infinity | 31.55 | air | stop |
| 15 | 84.346 | 5.2 | 1.76385 / 48.5 | element 8 |
| 16 | -330.244 | 1.5 | 1.7876 / 23.4 | element 9 |
| 17 | 500.351 | 6.03 | air |  |
| 18 | 119.964 | 5.15 | 1.84666 / 23.8 | element 10 |
| 19 | -81.582 | 1.71 | 1.6779 / 55.3 | element 11 |
| 20 | 38.192 | 3.96 | air |  |
| 21 | -65.854 | 1.63 | 1.762 / 40.1 | element 12 |
| 22 | 131.367 | 11.01 | air |  |
| 23 | 595.238 | 4.99 | 1.51633 / 64.1 | element 13 |
| 24 | -86.999 | 10.16 | air |  |
| 25 | 76.297 | 10.02 | 1.6134 / 44.3 | element 14 |
| 26 | -60.967 | 1.91 | 1.92286 / 18.9 | element 15 |
| 27 | -120.249 | 66.01 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 392.57 | mm | 1.57 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 66.01 | mm | 0.264 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 3.15 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
