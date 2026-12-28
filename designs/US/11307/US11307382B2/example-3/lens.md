# Camera lens, 8 elements, 82.5 mm, f/1.86

- lens: US11307382B2/example-3
- source: US11307382B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 82.5
- f_number: 1.86
- half_field_deg: 14.69
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup apparatus
including the same". It has 8 elements with spherical surfaces only. The focal length is 82.5 mm at
f/1.86, with a half field of 14.69 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.69 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 59.147 | 5.1 | 1.59349 / 67 | element 1 |
| 2 | 299.28 | 0.15 | air |  |
| 3 | 39.761 | 4.86 | 1.497 / 81.5 | element 2 |
| 4 | 83.75 | 6 | air |  |
| 5 | 31.094 | 5.4 | 1.59282 / 68.6 | element 3 |
| 6 | 93.251 | 0.77 | air |  |
| 7 | 179.792 | 1.2 | 1.738 / 32.3 | element 4 |
| 8 | 24.594 | 11.37 | air |  |
| 9 | infinity | 9.93 | air | stop |
| 10 | 77.264 | 2.23 | 1.804 / 46.5 | element 5 |
| 11 | -506.205 | 2.29 | air |  |
| 12 | -135.339 | 1 | 1.8061 / 33.3 | element 6 |
| 13 | 38.836 | 1.52 | air |  |
| 14 | 38.263 | 11.32 | 1.74077 / 27.8 | element 7 |
| 15 | -48.146 | 10.27 | air |  |
| 16 | -28.29 | 1.6 | 1.84666 / 23.8 | element 8 |
| 17 | -134.602 | 14.437781 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 82.5 | mm | 0.33 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 14.42 | mm | 0.0577 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 14.69 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih` (calculated 22.8255): the printed height is that without distortion.
