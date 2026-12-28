# Camera lens, 9 elements, 82.451 mm, f/2.88

- lens: US11307391B2/embodiment-1
- source: US11307391B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 82.451
- f_number: 2.88
- half_field_deg: 14.65
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by TAMRON CO., LTD. from the patent "Imaging lens and imaging device". It has 9
elements with spherical surfaces only. The focal length is 82.451 mm at f/2.88, with a half field of
14.65 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 10 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.655 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.693 | 5.728 | 1.84666 / 23.78 | element 1 |
| 2 | 197.291 | 0.398 | air |  |
| 3 | 21.405 | 6.088 | 1.497 / 81.61 | element 2 |
| 4 | -291.22 | 1 | 1.85478 / 24.8 | element 3 |
| 5 | 16.733 | 4.978 | air |  |
| 6 | 20.239 | 4.416 | 1.497 / 81.61 | element 4 |
| 7 | -509.327 | 1.816 | air |  |
| 8 | 325.013 | 1 | 1.85478 / 24.8 | element 5 |
| 9 | 27.486 | 4.548 | air |  |
| 10 | infinity | 7.124 | air | stop |
| 11 | 308.154 | 3.526 | 1.85478 / 24.8 | element 6 |
| 12 | -25.988 | 1.969 | air |  |
| 13 | -41.452 | 1 | 1.5168 / 64.2 | element 7 |
| 14 | 59.331 | 4.482 | air |  |
| 15 | -14.77 | 1 | 1.72916 / 54.67 | element 8 |
| 16 | -34.465 | 0.3 | air |  |
| 17 | 57.18 | 5.094 | 1.5168 / 64.2 | element 9 |
| 18 | -65.667 | 21.534 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 82.451 | mm | 0.33 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 14.655 deg | 21.633 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
