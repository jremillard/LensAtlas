# Telephoto lens, 17 elements, 778.7 mm, f/5.83

- lens: US10228534B2/example-14
- source: US10228534B2
- example: Numerical Example 14, TABLE-US-00014 in text.md
- type: telephoto lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 778.7
- f_number: 5.83
- half_field_deg: 1.59
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Optical system and image pickup
apparatus including the same". It has 17 elements with spherical surfaces only. The focal length is
778.7 mm at f/5.83, with a half field of 1.59 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 1.59 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 168.552 | 14.91 | 1.5927 / 35.3 | element 1 |
| 2 | 853.592 | 122.18 | air |  |
| 3 | 148.612 | 11.95 | 1.43387 / 95.1 | element 2 |
| 4 | -254.303 | 0.15 | air |  |
| 5 | -257.48 | 3.2 | 1.85478 / 24.8 | element 3 |
| 6 | 141.53 | 0.15 | air |  |
| 7 | 127.364 | 12.78 | 1.43387 / 95.1 | element 4 |
| 8 | -174.232 | 0.15 | air |  |
| 9 | 577.17 | 3.41 | 1.89286 / 20.4 | element 5 |
| 10 | 4707.875 | 3.6 | air |  |
| 11 | -190.967 | 3 | 1.804 / 46.6 | element 6 |
| 12 | 1388.4 | 88.7 | air |  |
| 13 | 145.654 | 7.22 | 1.59551 / 39.2 | element 7 |
| 14 | -226.906 | 2.8 | 1.6779 / 55.3 | element 8 |
| 15 | 984.208 | 3.28 | air |  |
| 16 | infinity | 63.32 | air | stop |
| 17 | -414.599 | 1.2 | 1.76385 / 48.5 | element 9 |
| 18 | 29.784 | 4.8 | 1.54814 / 45.8 | element 10 |
| 19 | -119.234 | 2 | air |  |
| 20 | 99.17 | 3.22 | 1.78472 / 25.7 | element 11 |
| 21 | -62.702 | 1.3 | 1.76385 / 48.5 | element 12 |
| 22 | 48.094 | 3.54 | air |  |
| 23 | -80.964 | 1.3 | 1.76385 / 48.5 | element 13 |
| 24 | 140.808 | 1.27 | air |  |
| 25 | 57.182 | 13.3 | 1.673 / 38.1 | element 14 |
| 26 | -35.514 | 1.3 | 1.59522 / 67.7 | element 15 |
| 27 | 74.378 | 17.6 | air |  |
| 28 | 112.883 | 7.02 | 1.65412 / 39.7 | element 16 |
| 29 | -43.326 | 1.7 | 1.89286 / 20.4 | element 17 |
| 30 | -99.977 | 84.94 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 778.7 | mm | 3.11 | printed | TABLE-US-00014 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 84.94 | mm | 0.389 | printed | TABLE-US-00014 or the text next to it |
| ih | image height of the chief ray, magnitude | 1.59 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
