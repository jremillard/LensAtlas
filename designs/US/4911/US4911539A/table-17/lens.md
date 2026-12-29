# Camera lens, 10 elements, 35.784 mm, f/3.5

- lens: US4911539A/table-17
- source: US4911539A
- example: Table 17, in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 35.784
- f_number: 3.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Micro zoom lens". It has 10 elements with
spherical surfaces only. The focal length is 35.784 mm at f/3.5.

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
| 1 | 16.527 | 2.95 | 1.5168 / 64.1 | element 1 |
| 2 | 283.195 | 1.3 | air |  |
| 3 | -50 | 1.5 | 1.84042 / 43.3 | element 2 |
| 4 | 28.531 | 1.6 | air |  |
| 5 | -13.141 | 2 | 1.62588 / 35.6 | element 3 |
| 6 | -21.216 | 0.2 | air |  |
| 7 | 350.054 | 3 | 1.7495 / 35.2 | element 4 |
| 8 | -37.132 | 0.2 | air |  |
| 9 | 35.426 | 4 | 1.54814 / 45.9 | element 5 |
| 10 | -9.725 | 1 | 1.86074 / 23 | element 6 |
| 11 | -16.307 | 1.71 | air |  |
| 12 | infinity | 1 | 1.86074 / 23 | element 7 |
| 13 | -86.074 | 8.6687 | air |  |
| 14 | -22.991 | 2.44 | 1.78472 / 25.8 | element 8 |
| 15 | -15.257 | 3.37 | air |  |
| 16 | -12.788 | 1.08 | 1.834 / 37.3 | element 9 |
| 17 | -42.069 | 1.9 | air |  |
| 18 | -17 | 1.18 | 1.834 / 37.3 | element 10 |
| 19 | -30.154 | 9.31009 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 35.784 | mm | 0.143 | printed | lens table of Table 17 in text.md |
| bf | paraxial focus from the last surface of the table |  | 9.3092 | mm | 0.0372 | printed | lens table of Table 17 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 13 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
