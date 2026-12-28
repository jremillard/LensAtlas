# Telephoto lens, 10 elements, 128.082 mm, f/3.6

- lens: US11307391B2/embodiment-4
- source: US11307391B2
- example: Embodiment 4, TABLE-US-00004 in text.md
- type: telephoto lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 128.082
- f_number: 3.6
- half_field_deg: 9.47
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by TAMRON CO., LTD. from the patent "Imaging lens and imaging device". It has 10
elements with spherical surfaces only. The focal length is 128.082 mm at f/3.6, with a half field of
9.47 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 11 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 9.474 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.19 | 5.198 | 1.84666 / 23.78 | element 1 |
| 2 | 156.551 | 0.3 | air |  |
| 3 | 28.77 | 6.06 | 1.497 / 81.61 | element 2 |
| 4 | 144.391 | 1.507 | 1.85478 / 24.8 | element 3 |
| 5 | 23.089 | 6.422 | air |  |
| 6 | 32.425 | 6.403 | 1.497 / 81.61 | element 4 |
| 7 | -46.56 | 1.251 | 1.56732 / 42.84 | element 5 |
| 8 | -343.279 | 1.798 | air |  |
| 9 | -7457.701 | 1.14 | 1.8061 / 33.27 | element 6 |
| 10 | 56.08 | 6.528 | air |  |
| 11 | infinity | 14.427 | air | stop |
| 12 | 150.9 | 3.874 | 1.72047 / 34.71 | element 7 |
| 13 | -22.839 | 1 | 1.5168 / 64.2 | element 8 |
| 14 | 66.523 | 15.153 | air |  |
| 15 | -19.546 | 1.185 | 1.72916 / 54.67 | element 9 |
| 16 | -55.459 | 1.19 | air |  |
| 17 | 115.254 | 4.725 | 1.5168 / 64.2 | element 10 |
| 18 | -51.434 | 30.71 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 128.082 | mm | 0.512 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 9.474 deg | 21.633 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
