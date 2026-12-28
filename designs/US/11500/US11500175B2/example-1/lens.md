# Telephoto lens, 13 elements, 131 mm, f/1.85

- lens: US11500175B2/example-1
- source: US11500175B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: telephoto lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 131
- f_number: 1.85
- half_field_deg: 9.38
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image capturing
apparatus including the same". It has 13 elements with spherical surfaces only. The focal length is
131 mm at f/1.85, with a half field of 9.38 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 9.38 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 193.557 | 7 | 1.618 / 63.4 | element 1 |
| 2 | -361.412 | 0.15 | air |  |
| 3 | 91.656 | 6 | 1.618 / 63.4 | element 2 |
| 4 | 237.665 | 0.15 | air |  |
| 5 | 57.624 | 15.3 | 1.43875 / 94.7 | element 3 |
| 6 | -144.282 | 2.7 | 1.8 / 29.8 | element 4 |
| 7 | 190.514 | 0.15 | air |  |
| 8 | 46.988 | 6.9 | 1.497 / 81.5 | element 5 |
| 9 | 116.289 | 1.9 | air |  |
| 10 | 136.733 | 3.4 | 1.95906 / 17.5 | element 6 |
| 11 | 971.695 | 0.1 | air |  |
| 12 | 110.549 | 2 | 1.8042 / 46.5 | element 7 |
| 13 | 34.395 | 5.9 | air |  |
| 14 | -970.336 | 1.8 | 1.72916 / 54.7 | element 8 |
| 15 | 41.116 | 12.35 | air |  |
| 16 | infinity | 27.2 | air | stop |
| 17 | 572.156 | 1.8 | 1.85478 / 24.8 | element 9 |
| 18 | 46.877 | 6.7 | 1.76385 / 48.5 | element 10 |
| 19 | -345.228 | 0.15 | air |  |
| 20 | 84.551 | 5.6 | 1.90043 / 37.4 | element 11 |
| 21 | -160.008 | 12.8 | air |  |
| 22 | -142.632 | 5.8 | 1.5927 / 35.3 | element 12 |
| 23 | -38.358 | 1.9 | 1.53172 / 48.8 | element 13 |
| 24 | 146.61 | 27.26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 131 | mm | 0.524 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 27.26 | mm | 0.109 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 9.38 deg | 21.63 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
