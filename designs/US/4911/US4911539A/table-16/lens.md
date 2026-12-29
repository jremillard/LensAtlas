# Camera lens, 10 elements, 36.041 mm, f/3.6

- lens: US4911539A/table-16
- source: US4911539A
- example: Table 16, in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36.041
- f_number: 3.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Micro zoom lens". It has 10 elements with
spherical surfaces only. The focal length is 36.041 mm at f/3.6.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.483 | 2.95 | 1.53172 / 49.1 | element 1 |
| 2 | 119.495 | 1.3 | air |  |
| 3 | -40 | 1.5 | 1.84042 / 43.3 | element 2 |
| 4 | 33.159 | 1.6 | air |  |
| 5 | -13.902 | 2 | 1.62588 / 35.6 | element 3 |
| 6 | -25.047 | 0.2 | air |  |
| 7 | 111.061 | 3 | 1.7495 / 35.2 | element 4 |
| 8 | -28.93 | 0.2 | air |  |
| 9 | 34.537 | 4 | 1.51454 / 54.6 | element 5 |
| 10 | -10.252 | 1 | 1.86074 / 23 | element 6 |
| 11 | -17.055 | 2.18 | air |  |
| 12 | -116.105 | 1.2 | 1.7552 / 27.6 | element 7 |
| 13 | -51.124 | 10.1835 | air |  |
| 14 | -36.708 | 2.7 | 1.80458 / 25.5 | element 8 |
| 15 | -14.692 | 1.66 | air |  |
| 16 | -12.526 | 1.2 | 1.834 / 37.3 | element 9 |
| 17 | -49.501 | 2.1 | air |  |
| 18 | -17.095 | 1.3 | 1.834 / 37.3 | element 10 |
| 19 | -39.836 | 9.954477 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36.0407 | mm | 0.144 | printed | lens table of Table 16 in text.md |
| bf | paraxial focus from the last surface of the table |  | 9.9546 | mm | 0.0398 | printed | lens table of Table 16 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 13 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
