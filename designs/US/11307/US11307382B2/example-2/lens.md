# Camera lens, 7 elements, 82.5 mm, f/1.86

- lens: US11307382B2/example-2
- source: US11307382B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 82.5
- f_number: 1.86
- half_field_deg: 14.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup apparatus
including the same". It has 7 elements with spherical surfaces only. The focal length is 82.5 mm at
f/1.86, with a half field of 14.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.698 | 6.48 | 1.6968 / 55.5 | element 1 |
| 2 | 13605.519 | 6.2 | air |  |
| 3 | 36.11 | 5.12 | 1.59282 / 68.6 | element 2 |
| 4 | 91.341 | 1.95 | air |  |
| 5 | -905.701 | 1.2 | 1.6727 / 32.1 | element 3 |
| 6 | 31.425 | 13.27 | air |  |
| 7 | infinity | 10.05 | air | stop |
| 8 | 116.751 | 2.92 | 1.72916 / 54.7 | element 4 |
| 9 | -117.67 | 2.54 | air |  |
| 10 | -62.813 | 1 | 1.8 / 29.8 | element 5 |
| 11 | 60.998 | 3.97 | air |  |
| 12 | 66.454 | 9.06 | 1.95375 / 32.3 | element 6 |
| 13 | -61.225 | 19.52 | air |  |
| 14 | -33.369 | 1.6 | 1.78472 / 25.7 | element 7 |
| 15 | -73.589 | 16.344993 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 82.5 | mm | 0.33 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 16.35 | mm | 0.0654 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 14.7 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih` (calculated 22.0941): the printed height is that without distortion.
