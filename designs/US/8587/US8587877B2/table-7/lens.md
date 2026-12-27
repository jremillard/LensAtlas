# Camera lens, 10 elements, 7.85 mm, f/2.95

- lens: US8587877B2/table-7
- source: US8587877B2
- example: Table 7, TABLE-US-00007 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.85
- f_number: 2.95
- half_field_deg: 44.95
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Panasonic Corporation from the patent "Imaging optical system, interchangeable lens
apparatus and camera system". It has 10 elements with spherical surfaces only. The focal length is
7.85 mm at f/2.95, with a half field of 44.95 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 44.95 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.254 | 1.7 | 1.6968 / 55.5 | element 1 |
| 2 | 14.299 | 7.18 | air |  |
| 3 | 142.5 | 1.5 | 1.6968 / 55.5 | element 2 |
| 4 | 11.257 | 6.27 | air |  |
| 5 | -47.621 | 2.9 | 1.80518 / 25.5 | element 3 |
| 6 | -19.391 | 0.56 | air |  |
| 7 | -17.239 | 0.8 | 1.497 / 81.6 | element 4 |
| 8 | 750 | 3.06 | air |  |
| 9 | 14.505 | 2.2 | 1.8061 / 33.3 | element 5 |
| 10 | 52.423 | 4.608 | air |  |
| 11 | infinity | 2.402 | air | stop |
| 12 | -86.523 | 1.6 | 1.7725 / 49.6 | element 6 |
| 13 | -16.697 | 0.23 | air |  |
| 14 | -16.036 | 3 | 1.58913 / 61.3 | element 7 |
| 15 | -6.087 | 1.82 | 1.84666 / 23.8 | element 8 |
| 16 | -14.719 | 4.513 | air |  |
| 17 | 500 | 2.8 | 1.618 / 63.4 | element 9 |
| 18 | -24.06 | 2.105 | air |  |
| 19 | 106.24 | 2.4 | 1.5168 / 64.2 | element 10 |
| 20 | -106.24 | 16.168987 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.85 | mm | 0.0314 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 16.169 | mm | 0.0647 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 44.95 deg | 10.831 | mm | 0.217 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `ih`
  (calculated 6.01744). The patent means something else, or the number was misread.
