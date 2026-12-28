# Camera lens, 9 elements, 82.48 mm, f/1.86

- lens: US11480774B2/example-2
- source: US11480774B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 82.48
- f_number: 1.86
- half_field_deg: 14.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and imaging apparatus having
the same". It has 9 elements with spherical surfaces only. The focal length is 82.48 mm at f/1.86,
with a half field of 14.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 103.406 | 3.5 | 1.6516 / 58.5 | element 1 |
| 2 | 1155.186 | 0.5 | air |  |
| 3 | 52.833 | 4.34 | 1.497 / 81.5 | element 2 |
| 4 | 140.084 | 7.96 | air |  |
| 5 | 34.258 | 5.88 | 1.59522 / 67.7 | element 3 |
| 6 | 189.23 | 2.21 | air |  |
| 7 | 1168.433 | 1.5 | 1.69895 / 30.1 | element 4 |
| 8 | 28.297 | 10.57 | air |  |
| 9 | infinity | 2.29 | air | stop |
| 10 | 230.601 | 1.3 | 1.72047 / 34.7 | element 5 |
| 11 | 43.406 | 3.9 | 1.90043 / 37.4 | element 6 |
| 12 | -159.612 | 3.01 | air |  |
| 13 | -72.8 | 1.15 | 1.72916 / 54.7 | element 7 |
| 14 | 43.884 | 8.88 | air |  |
| 15 | 60.674 | 7.82 | 1.804 / 46.5 | element 8 |
| 16 | -51.099 | 15.13 | air |  |
| 17 | -33.223 | 1.7 | 1.84666 / 23.8 | element 9 |
| 18 | -69.22 | 16.84 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 82.48 | mm | 0.33 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 16.84 | mm | 0.0674 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 14.7 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih` (calculated 22.3406): the printed height is that without distortion.
