# Camera lens, 7 elements, 3.882 mm, f/2.15

- lens: US10527822B2/embodiment-1
- source: US10527822B2
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.882
- f_number: 2.15
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has 7 elements
with spherical surfaces only. The focal length is 3.882 mm at f/2.15.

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
| 1 | 2.536 | 0.24 | 1.6713 / 19.24 | element 1 |
| 2 | 1.428 | 0.1 | air |  |
| 3 | 1.977 | 0.545 | 1.854 / 40.38 | element 2 |
| 4 | 16.029 | 0.075 | air |  |
| 5 | 9.274 | 0.768 | 1.5346 / 56.07 | element 3 |
| 6 | -45.023 | 0.574 | air |  |
| 7 | 7.744 | 0.206 | 1.6509 / 21.52 | element 4 |
| 8 | 3.771 | 0.198 | air |  |
| 9 | -4.361 | 0.671 | 1.5352 / 56.09 | element 5 |
| 10 | -0.948 | 0.03 | air |  |
| 11 | 91.971 | 0.34 | 1.713 / 53.94 | element 6 |
| 12 | 8.073 | 0.03 | air |  |
| 13 | 3.344 | 0.246 | 1.5352 / 56.09 | element 7 |
| 14 | 0.927 | 0.617 | air |  |
| 15 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 16 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.882 | mm | 0.0155 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The F-number 2.15 is the one printed for embodiment 1 in the table that compares the embodiments.
