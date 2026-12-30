# Camera lens, 7 elements, 3.57 mm, f/1.799

- lens: US10558017B2/embodiment-1
- source: US10558017B2
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.57
- f_number: 1.799
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has 7 elements
with spherical surfaces only. The focal length is 3.57 mm at f/1.799.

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
| 1 | 1.708 | 0.449 | 1.544 / 56.1 | element 1 |
| 2 | 2.828 | 0.057 | air |  |
| 3 | 1.283 | 0.19 | 1.733 / 48.9 | element 2 |
| 4 | 1.27 | 0.171 | air |  |
| 5 | 5.991 | 0.626 | 1.544 / 56.1 | element 3 |
| 6 | -2.436 | 0.03 | air |  |
| 7 | -3.94 | 0.23 | 1.64 / 22.4 | element 4 |
| 8 | 10.381 | 0.265 | air |  |
| 9 | -4 | 0.409 | 1.64 / 22.4 | element 5 |
| 10 | 24.364 | 0.13 | air |  |
| 11 | 2.464 | 0.6 | 1.73 / 40.5 | element 6 |
| 12 | -3.086 | 0.326 | air |  |
| 13 | -2.200293 | 0.25 | 1.535 / 56.1 | element 7 |
| 14 | 2.289323 | 0.175 | air |  |
| 15 | infinity | 0.21 | 1.516 / 64.16 |  |
| 16 | infinity | 0.483 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.57 | mm | 0.0143 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The F-number is the one the patent names for the invention as a whole, not next to the table.
