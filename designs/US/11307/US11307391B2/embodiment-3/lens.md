# Telephoto lens, 7 elements, 125.92 mm, f/1.85

- lens: US11307391B2/embodiment-3
- source: US11307391B2
- example: Embodiment 3, TABLE-US-00003 in text.md
- type: telephoto lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 125.92
- f_number: 1.85
- half_field_deg: 9.65
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by TAMRON CO., LTD. from the patent "Imaging lens and imaging device". It has 7
elements with spherical surfaces only. The focal length is 125.92 mm at f/1.85, with a half field of
9.65 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 10 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 9.646 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 83.194 | 8.884 | 1.84666 / 23.78 | element 1 |
| 2 | 1523.994 | 6.414 | air |  |
| 3 | 46.967 | 13.028 | 1.497 / 81.61 | element 2 |
| 4 | -205.07 | 2.702 | 1.85478 / 24.8 | element 3 |
| 5 | 38.316 | 8.519 | air |  |
| 6 | 41.665 | 9.008 | 1.72916 / 54.67 | element 4 |
| 7 | -903.566 | 2.438 | air |  |
| 8 | -318.152 | 2.107 | 1.85883 / 30 | element 5 |
| 9 | 39.118 | 18.497 | air |  |
| 10 | infinity | 9.254 | air | stop |
| 11 | 138.564 | 6.703 | 1.85883 / 30 | element 6 |
| 12 | -64.449 | 21.202 | air |  |
| 13 | -52.467 | 1.282 | 1.8061 / 33.27 | element 7 |
| 14 | -181.546 | 34.799 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 125.92 | mm | 0.504 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 9.646 deg | 21.633 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
