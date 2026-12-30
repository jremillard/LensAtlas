# Camera lens, 6 elements, 4.149 mm, f/1

- lens: US10613294B2/embodiment-1
- source: US10613294B2
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.149
- f_number: 1
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has 6 elements
with spherical surfaces only. The focal length is 4.149 mm at f/1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.844 | 0.46 | 1.6963 / 56.3 | element 1 |
| 2 | 2.905 | 0.282 | air |  |
| 3 | 4.721 | 0.385 | 1.514 / 56.8 | element 2 |
| 4 | 10.799 | 0.205 | air |  |
| 5 | -1510.801 | 0.292 | 1.6659 / 20.5 | element 3 |
| 6 | -1481.96 | 0.2 | air |  |
| 7 | -3.108 | 0.635 | 1.7057 / 52.15 | element 4 |
| 8 | -1.582 | 0.077 | air |  |
| 9 | -1.447 | 0.272 | 1.7009 / 25.6 | element 5 |
| 10 | -3.736 | 0.266 | air |  |
| 11 | 1.65 | 1.003 | 1.527 / 32 | element 6 |
| 12 | 1.64 | 0.614 | air |  |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.149 | mm | 0.0166 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The F-number is the one the patent names for the invention as a whole, not next to the table.
