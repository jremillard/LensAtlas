# Wide-angle lens, 18 elements, -5.2 mm, f/2.91

- lens: US12517332B2/example-1
- source: US12517332B2
- example: Numerical Example 1, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: -5.2
- f_number: 2.91
- half_field_deg: 94.01
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by CANON KABUSHIKI KAISHA from the patent "Lens apparatus and image pickup
apparatus having the same". It has 18 elements with spherical surfaces only. The focal length is
-5.2 mm at f/2.91, with a half field of 94.01 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 94.01 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.827 | 1.2 | 2.00069 / 25.5 | element 1 |
| 2 | 6.712 | 4.39 | air |  |
| 3 | 18.337 | 1 | 1.8081 / 22.8 | element 2 |
| 4 | 7.051 | 4.66 | air |  |
| 5 | -7.891 | 1 | 1.59522 / 67.7 | element 3 |
| 6 | 13.103 | 1.2 | air |  |
| 7 | 32.327 | 3.48 | 2.001 / 29.1 | element 4 |
| 8 | -15.953 | 0.2 | air |  |
| 9 | infinity | 12 | 1.883 / 40.8 |  |
| 10 | infinity | 0.5 | air |  |
| 11 | infinity | 0.5 | air | stop |
| 12 | 40.114 | 1 | 1.738 / 32.3 | element 5 |
| 13 | 13.261 | 3.75 | 1.59522 / 67.7 | element 6 |
| 14 | -13.765 | 12.54 | air |  |
| 15 | 10.566 | 6.92 | 1.59522 / 67.7 | element 7 |
| 16 | -21.744 | 0.34 | air |  |
| 17 | -19.126 | 1.2 | 1.85478 / 24.8 | element 8 |
| 18 | 9.629 | 1.24 | air |  |
| 19 | 18.202 | 6.18 | 2.001 / 29.1 | element 9 |
| 20 | -18.793 | 1.34 | air |  |
| 21 | -9.726 | 0.8 | 1.738 / 32.3 | element 10 |
| 22 | -26.088 | 0.96 | air |  |
| 23 | 43.841 | 8.66 | 1.72916 / 54.7 | element 11 |
| 24 | -20.507 | 23.06 | air |  |
| 25 | -206.735 | 3.67 | 2.00069 / 25.5 | element 12 |
| 26 | -32.407 | 2.23 | air |  |
| 27 | 18.439 | 4.18 | 1.43875 / 94.7 | element 13 |
| 28 | -19.222 | 1 | 1.66565 / 35.6 | element 14 |
| 29 | -1197.331 | 11.87 | air |  |
| 30 | 95.703 | 1 | 2.001 / 29.1 | element 15 |
| 31 | 14.354 | 3.65 | 1.43875 / 94.7 | element 16 |
| 32 | -26.746 | 0.2 | air |  |
| 33 | 27.807 | 2.67 | 1.48749 / 70.2 | element 17 |
| 34 | -292.388 | 0.2 | air |  |
| 35 | 19.161 | 3.72 | 1.48749 / 70.2 | element 18 |
| 36 | 63.905 | 28.4 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -5.2 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 28.4 | mm | 0.114 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Image height 8.55 mm: a field angle of 90 degrees or more can not be set up as an angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
