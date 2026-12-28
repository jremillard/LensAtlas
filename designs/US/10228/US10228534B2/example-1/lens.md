# Telephoto lens, 16 elements, 392.55 mm, f/2.9

- lens: US10228534B2/example-1
- source: US10228534B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: telephoto lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 392.55
- f_number: 2.9
- half_field_deg: 3.15
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Optical system and image pickup
apparatus including the same". It has 16 elements with spherical surfaces only. The focal length is
392.55 mm at f/2.9, with a half field of 3.15 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 3.15 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 150.642 | 16.15 | 1.5927 / 35.3 | element 1 |
| 2 | 730.042 | 100 | air |  |
| 3 | 107.703 | 14.79 | 1.43387 / 95.1 | element 2 |
| 4 | -328.442 | 0.27 | air |  |
| 5 | -318.403 | 3 | 1.85478 / 24.8 | element 3 |
| 6 | 87.265 | 3.08 | air |  |
| 7 | 88.737 | 12.63 | 1.43387 / 95.1 | element 4 |
| 8 | -1026.629 | 35 | air |  |
| 9 | 68.568 | 6.1 | 1.89286 / 20.4 | element 5 |
| 10 | 127.179 | 5 | air |  |
| 11 | 68.368 | 2.3 | 1.65412 / 39.7 | element 6 |
| 12 | 43.418 | 1.15 | air |  |
| 13 | 48.83 | 7.97 | 1.43387 / 95.1 | element 7 |
| 14 | 133.424 | 7.57 | air |  |
| 15 | infinity | 5.89 | air | stop |
| 16 | -3151.717 | 1.87 | 1.91082 / 35.3 | element 8 |
| 17 | 61.271 | 30.34 | air |  |
| 18 | 97.234 | 1.76 | 1.92286 / 20.9 | element 9 |
| 19 | 63.011 | 9.17 | 1.56732 / 42.8 | element 10 |
| 20 | -96.758 | 1.07 | air |  |
| 21 | 110.488 | 4.14 | 1.85025 / 30.1 | element 11 |
| 22 | -106.157 | 1.44 | 1.59522 / 67.7 | element 12 |
| 23 | 36.77 | 5.26 | air |  |
| 24 | -77.293 | 1.47 | 1.72916 / 54.7 | element 13 |
| 25 | 75.82 | 4.11 | air |  |
| 26 | 89.505 | 10 | 1.64769 / 33.8 | element 14 |
| 27 | -216.973 | 0.15 | air |  |
| 28 | 77.954 | 12.44 | 1.738 / 32.3 | element 15 |
| 29 | -58.563 | 2 | 1.80809 / 22.8 | element 16 |
| 30 | infinity | 65.15 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 392.55 | mm | 1.57 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 65.15 | mm | 0.261 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 3.15 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
