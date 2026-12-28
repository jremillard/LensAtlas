# Camera lens, 11 elements, 98 mm, f/2.06

- lens: US10754169B2/embodiment-2
- source: US10754169B2
- example: Embodiment 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 98
- f_number: 2.06
- half_field_deg: 12.45
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup apparatus
including the same". It has 11 elements with spherical surfaces only. The focal length is 98 mm at
f/2.06, with a half field of 12.45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.45 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 72.817 | 4.49 | 1.91082 / 35.3 | element 1 |
| 2 | 188.084 | 0.15 | air |  |
| 3 | 34.437 | 9.01 | 1.59522 / 67.7 | element 2 |
| 4 | 180.663 | 4.44 | air |  |
| 5 | 223.1 | 2.4 | 1.738 / 32.3 | element 3 |
| 6 | 25.883 | 16.65 | air |  |
| 7 | 55.885 | 1.2 | 1.76182 / 26.5 | element 4 |
| 8 | 23.989 | 5.86 | 1.8515 / 40.8 | element 5 |
| 9 | 163.506 | 2.5 | air |  |
| 10 | infinity | 1.5 | air | stop |
| 11 | -335.995 | 1 | 1.6398 / 34.5 | element 6 |
| 12 | 76.326 | 1.92 | air |  |
| 13 | -114.883 | 4.37 | 1.80809 / 22.8 | element 7 |
| 14 | -25.404 | 1 | 1.673 / 38.1 | element 8 |
| 15 | 47.468 | 3.5 | air |  |
| 16 | 70.991 | 5.64 | 1.72916 / 54.7 | element 9 |
| 17 | -35.412 | 1.2 | 1.84666 / 23.8 | element 10 |
| 18 | -111.302 | 8.38 | air |  |
| 19 | 97.2 | 3.88 | 1.84666 / 23.8 | element 11 |
| 20 | -1041.667 | 39.99 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 98 | mm | 0.392 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 39.99 | mm | 0.16 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 12.45 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
