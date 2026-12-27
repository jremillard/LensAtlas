# Camera lens, 10 elements, 7.735 mm, f/3.61

- lens: US8587877B2/table-1
- source: US8587877B2
- example: Table 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.735
- f_number: 3.61
- half_field_deg: 44.95
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Panasonic Corporation from the patent "Imaging optical system, interchangeable lens
apparatus and camera system". It has 10 elements with spherical surfaces only. The focal length is
7.735 mm at f/3.61, with a half field of 44.95 degrees.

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
| 1 | 37.341 | 1.7 | 1.8061 / 40.7 | element 1 |
| 2 | 14.839 | 6.839 | air |  |
| 3 | 76.145 | 1.5 | 1.713 / 53.9 | element 2 |
| 4 | 9.969 | 7.965 | air |  |
| 5 | -25.963 | 2.15 | 1.80518 / 25.5 | element 3 |
| 6 | -15.329 | 0.509 | air |  |
| 7 | -13.756 | 0.8 | 1.618 / 63.4 | element 4 |
| 8 | -45.14 | 0.15 | air |  |
| 9 | 19.039 | 3.2 | 1.80518 / 25.5 | element 5 |
| 10 | 102.845 | 6.93 | air |  |
| 11 | infinity | 1.8 | air | stop |
| 12 | -750 | 1.78 | 1.8061 / 40.7 | element 6 |
| 13 | -19.93 | 0.17 | air |  |
| 14 | -33.275 | 2.9 | 1.62041 / 60.3 | element 7 |
| 15 | -7.039 | 1.3 | 1.84666 / 23.8 | element 8 |
| 16 | -22.096 | 4.566 | air |  |
| 17 | -118.519 | 2.8 | 1.618 / 63.4 | element 9 |
| 18 | -19.73 | 1.75 | air |  |
| 19 | 97.641 | 3.1 | 1.497 / 81.6 | element 10 |
| 20 | -97.641 | 16.964657 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.735 | mm | 0.0309 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 16.965 | mm | 0.0679 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 44.95 deg | 10.824 | mm | 0.216 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `ih`
  (calculated 5.93761). The patent means something else, or the number was misread.
