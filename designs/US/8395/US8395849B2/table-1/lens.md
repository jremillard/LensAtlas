# Camera lens, 9 elements, 40 mm, f/2.82

- lens: US8395849B2/table-1
- source: US8395849B2
- example: Table 1, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 40
- f_number: 2.82
- half_field_deg: 20.35
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Imaging lens, optical apparatus equipped with
imaging lens and method for manufacturing imaging lens". It has 9 elements with spherical surfaces
only. The focal length is 40 mm at f/2.82, with a half field of 20.35 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.35 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.1179 | 3.35 | 1.80518 / 25.42 | element 1 |
| 2 | 38.5567 | 0.3 | air |  |
| 3 | 28.309 | 1.85 | 1.744 / 44.79 | element 2 |
| 4 | 12.414 | 12.4231 | air |  |
| 5 | 36.7256 | 6.1 | 1.7725 / 49.6 | element 3 |
| 6 | -15.6437 | 1.5 | 1.54814 / 45.78 | element 4 |
| 7 | 214.8756 | 3 | air |  |
| 8 | infinity | 3 | air | stop |
| 9 | -21.4651 | 1.4 | 1.74077 / 27.79 | element 5 |
| 10 | 62.7506 | 1.7 | air |  |
| 11 | -68.6301 | 3.3 | 1.6516 / 58.55 | element 6 |
| 12 | -21.4842 | 0.24 | air |  |
| 13 | 102.3954 | 3.9 | 1.741 / 52.64 | element 7 |
| 14 | -32.9686 | 2.1725 | air |  |
| 15 | -203.3365 | 1.6 | 1.7725 / 49.6 | element 8 |
| 16 | 25.9553 | 0.8 | air |  |
| 17 | 27.2693 | 4.7 | 1.54814 / 45.78 | element 9 |
| 18 | -59.241 | 38.498266 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 40 | mm | 0.16 | printed | lens table of Table 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 38.499 | mm | 0.154 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 4, 14 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
