# Camera lens, 10 elements, 39.14 mm, f/3.76

- lens: US8395849B2/table-5
- source: US8395849B2
- example: Table 5, in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 39.14
- f_number: 3.76
- half_field_deg: 19.89
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Imaging lens, optical apparatus equipped with
imaging lens and method for manufacturing imaging lens". It has 10 elements with spherical surfaces
only. The focal length is 39.14 mm at f/3.76, with a half field of 19.89 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 19.895 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.2302 | 2 | 1.48749 / 70.4 | element 1 |
| 2 | 17.3305 | 2.64 | air |  |
| 3 | 49.6086 | 1 | 1.48749 / 70.45 | element 2 |
| 4 | 14.4559 | 2.12 | air |  |
| 5 | 31.2482 | 3 | 1.762 / 40.11 | element 3 |
| 6 | -79.9498 | 6.16 | air |  |
| 7 | 27.4214 | 4 | 1.61272 / 58.73 | element 4 |
| 8 | -23.9284 | 0.1 | air |  |
| 9 | -65.2739 | 2 | 1.61293 / 37 | element 5 |
| 10 | 14.0969 | 12.0835 | air |  |
| 11 | infinity | 4 | air | stop |
| 12 | -48.3211 | 1.2 | 1.62588 / 35.7 | element 6 |
| 13 | 39.1123 | 4 | 1.618 / 63.38 | element 7 |
| 14 | -19.8696 | 0.1 | air |  |
| 15 | 71.4649 | 3.45 | 1.61881 / 63.73 | element 8 |
| 16 | -484.0506 | 3.7111 | air |  |
| 17 | -212.3723 | 1.2 | 1.54814 / 45.79 | element 9 |
| 18 | 38.9548 | 1.55 | air |  |
| 19 | -304.0438 | 2.55 | 1.744 / 44.79 | element 10 |
| 20 | -46.298 | 41.082648 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 39.14 | mm | 0.157 | printed | lens table of Table 5 in text.md |
| bf | paraxial focus from the last surface of the table |  | 41.09 | mm | 0.164 | printed | lens table of Table 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 10, 16 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
