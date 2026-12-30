# Camera lens, 6 elements, 28.5 mm, f/2.8

- lens: US4333714A/table-ii
- source: US4333714A
- example: Table II, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.5
- f_number: 2.8
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Vivitar Corporation from the patent "Compact wide angle lens". It has 6 elements
with spherical surfaces only. The focal length is 28.5 mm at f/2.8, with a half field of 38 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 86.471 | 2.33 | 1.623 / 58.1 | element 1 |
| 2 | 374.462 | 0.2 | air |  |
| 3 | 34.088 | 2.2 | 1.623 / 58.1 | element 2 |
| 4 | 10.501 | 14.98 | air |  |
| 5 | 25.29 | 10 | 1.668 / 41.9 | element 3 |
| 6 | -21.22 | 3.85 | air |  |
| 7 | -15.006 | 1.5 | 1.805 / 25.5 | element 4 |
| 8 | 47.997 | 0.9 | air |  |
| 9 | -83.296 | 2.71 | 1.743 / 49.2 | element 5 |
| 10 | -16.598 | 0.2 | air |  |
| 11 | -105.513 | 2.13 | 1.697 / 55.5 | element 6 |
| 12 | -29.517 | 38.25596 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.5 | mm | 0.114 | printed | lens table of Table II in text.md |
| bf | paraxial focus from the last surface of the table |  | 38.3 | mm | 0.153 | printed | lens table of Table II in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The field is the one the patent names for the invention as a whole, not next to the table.
