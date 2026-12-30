# Camera lens, 6 elements, 4.212 mm, f/1

- lens: US10554911B2/embodiment-1
- source: US10554911B2
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.212
- f_number: 1
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has 6 elements
with spherical surfaces only. The focal length is 4.212 mm at f/1.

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
| 1 | 1.845 | 0.349 | 1.7535 / 56.3 | element 1 |
| 2 | 2.253 | 0.206 | air |  |
| 3 | 2.706 | 0.443 | 1.514 / 56.8 | element 2 |
| 4 | 5.638 | 0.302 | air |  |
| 5 | -1033.508 | 0.253 | 1.6716 / 20.56 | element 3 |
| 6 | -192.068 | 0.25 | air |  |
| 7 | -2.785 | 0.492 | 1.701 / 59.55 | element 4 |
| 8 | -1.527 | 0.073 | air |  |
| 9 | -1.807 | 0.25 | 1.614 / 25.6 | element 5 |
| 10 | -10.331 | 0.237 | air |  |
| 11 | 1.63 | 0.976 | 1.4983 / 41.31 | element 6 |
| 12 | 1.909 | 0.722 | air |  |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.707 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.212 | mm | 0.0168 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The F-number is the one the patent names for the invention as a whole, not next to the table.
