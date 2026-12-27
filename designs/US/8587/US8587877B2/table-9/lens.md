# Camera lens, 9 elements, 7.592 mm, f/3.61

- lens: US8587877B2/table-9
- source: US8587877B2
- example: Table 9, TABLE-US-00009 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.592
- f_number: 3.61
- half_field_deg: 44.95
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Panasonic Corporation from the patent "Imaging optical system, interchangeable lens
apparatus and camera system". It has 9 elements with spherical surfaces only. The focal length is
7.592 mm at f/3.61, with a half field of 44.95 degrees.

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
| 1 | 49.082 | 2 | 1.60311 / 60.7 | element 1 |
| 2 | 16.284 | 7.932 | air |  |
| 3 | 100.849 | 2 | 1.6968 / 55.5 | element 2 |
| 4 | 10.253 | 9.105 | air |  |
| 5 | 18.23 | 3.5 | 1.71736 / 29.5 | element 3 |
| 6 | -32.781 | 0.5 | air |  |
| 7 | -46.143 | 1 | 1.8061 / 40.7 | element 4 |
| 8 | 8.795 | 1 | air |  |
| 9 | 12.807 | 3.4 | 1.71736 / 29.5 | element 5 |
| 10 | 311.93 | 3.715 | air |  |
| 11 | infinity | 2.454 | air | stop |
| 12 | -58.765 | 3.4 | 1.7725 / 49.6 | element 6 |
| 13 | -12.403 | 0.2 | air |  |
| 14 | infinity | 4 | 1.58913 / 61.3 | element 7 |
| 15 | -8.78 | 2.3 | 1.84666 / 23.8 | element 8 |
| 16 | -31.509 | 6.246 | air |  |
| 17 | infinity | 2.952 | 1.618 / 63.4 | element 9 |
| 18 | -24.646 | 17.510061 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.592 | mm | 0.0304 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 17.513 | mm | 0.0701 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 44.95 deg | 10.816 | mm | 0.216 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `ih`
  (calculated 5.84433). The patent means something else, or the number was misread.
