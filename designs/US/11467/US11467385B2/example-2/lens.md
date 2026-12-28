# Telephoto lens, 20 elements, 111.55 mm, f/2.92

- lens: US11467385B2/example-2
- source: US11467385B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: telephoto lens
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 111.55
- f_number: 2.92
- half_field_deg: 10.98
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by CANON KABUSHIKI KAISHA from the patent "Optical system and imaging apparatus
including the same". It has 20 elements with spherical surfaces only. The focal length is 111.55 mm
at f/2.92, with a half field of 10.98 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 10.98 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 85.29 | 5.22 | 1.9165 / 31.6 | element 1 |
| 2 | -257.004 | 2.93 | 1.57135 / 53 | element 2 |
| 3 | 38.839 | 1.99 | air |  |
| 4 | 57.219 | 6.93 | 1.43875 / 94.9 | element 3 |
| 5 | -99.117 | 0.1 | air |  |
| 6 | 90.064 | 6.53 | 1.53775 / 74.7 | element 4 |
| 7 | -49.382 | 0.97 | 2.001 / 29.1 | element 5 |
| 8 | -279.109 | 0.1 | air |  |
| 9 | 36.255 | 6.06 | 1.43875 / 94.9 | element 6 |
| 10 | -103.644 | 0.1 | air |  |
| 11 | -201.431 | 0.95 | 1.816 / 46.6 | element 7 |
| 12 | 30.483 | 4.64 | air |  |
| 13 | -93.27 | 0.97 | 1.59282 / 68.6 | element 8 |
| 14 | 32.887 | 4.07 | 1.78472 / 25.7 | element 9 |
| 15 | 227.24 | 18.64 | air |  |
| 16 | infinity | 0.47 | air |  |
| 17 | infinity | 10.24 | air | stop |
| 18 | 686.622 | 4.34 | 1.53775 / 74.7 | element 10 |
| 19 | -53.732 | 17.27 | air |  |
| 20 | 62.211 | 4.29 | 1.43875 / 94.9 | element 11 |
| 21 | -76.198 | 0.07 | air |  |
| 22 | 93.757 | 4.03 | 1.53775 / 74.7 | element 12 |
| 23 | -45.927 | 1.82 | 1.7552 / 27.5 | element 13 |
| 24 | -153.709 | 1.12 | air |  |
| 25 | 311.541 | 4.4 | 1.8061 / 33.3 | element 14 |
| 26 | 32.686 | 1.36 | air |  |
| 27 | 35.676 | 2.98 | 1.64 / 60.1 | element 15 |
| 28 | 43.556 | 5 | 1.95906 / 17.5 | element 16 |
| 29 | 50.034 | 4.71 | air |  |
| 30 | -1008.598 | 5.03 | 1.64769 / 33.8 | element 17 |
| 31 | -22.613 | 2 | 1.51633 / 64.1 | element 18 |
| 32 | 57.92 | 9.8 | air |  |
| 33 | -20.232 | 1.68 | 1.53775 / 74.7 | element 19 |
| 34 | -105.272 | 0.2 | air |  |
| 35 | 68.348 | 5.72 | 1.755 / 52.3 | element 20 |
| 36 | -260.009 | 22 | air |  |
| 37 | infinity | 1.5 | 1.51633 / 64.1 |  |
| 38 | infinity | 0.36 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 111.55 | mm | 0.446 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 23.35 | mm | 0.0934 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 10.98 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
