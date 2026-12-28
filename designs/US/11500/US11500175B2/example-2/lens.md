# Telephoto lens, 14 elements, 150 mm, f/1.85

- lens: US11500175B2/example-2
- source: US11500175B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: telephoto lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 150
- f_number: 1.85
- half_field_deg: 8.21
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image capturing
apparatus including the same". It has 14 elements with spherical surfaces only. The focal length is
150 mm at f/1.85, with a half field of 8.21 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 8.21 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 156.397 | 8.7 | 1.618 / 63.4 | element 1 |
| 2 | -596.93 | 0.15 | air |  |
| 3 | 98.758 | 7.6 | 1.618 / 63.4 | element 2 |
| 4 | 349.28 | 0.15 | air |  |
| 5 | 62.12 | 17.1 | 1.43875 / 94.7 | element 3 |
| 6 | -153.681 | 2.7 | 1.738 / 32.3 | element 4 |
| 7 | 126.09 | 0.3 | air |  |
| 8 | 46.522 | 9.3 | 1.497 / 81.5 | element 5 |
| 9 | 138.993 | 1.5 | air |  |
| 10 | 128.047 | 4.9 | 1.95906 / 17.5 | element 6 |
| 11 | 552.619 | 0.1 | air |  |
| 12 | 124.485 | 2 | 1.83481 / 42.7 | element 7 |
| 13 | 32.185 | 6.1 | air |  |
| 14 | 1000.738 | 1.8 | 1.804 / 46.6 | element 8 |
| 15 | 42.828 | 12.9 | air |  |
| 16 | infinity | 4.9 | air | stop |
| 17 | -121.55 | 2.5 | 1.84666 / 23.8 | element 9 |
| 18 | -83.173 | 31.5 | air |  |
| 19 | 81.632 | 1.8 | 1.84666 / 23.8 | element 10 |
| 20 | 42.177 | 7.8 | 1.6968 / 55.5 | element 11 |
| 21 | 1000.983 | 0.15 | air |  |
| 22 | 62.883 | 6.5 | 1.6968 / 55.5 | element 12 |
| 23 | -407.497 | 1 | air |  |
| 24 | 262.582 | 5.4 | 1.85025 / 30.1 | element 13 |
| 25 | -80.645 | 1.9 | 1.76385 / 48.5 | element 14 |
| 26 | 52.606 | 26.23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 150 | mm | 0.6 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 8.21 deg | 21.63 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
