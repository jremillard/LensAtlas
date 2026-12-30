# Camera lens, 6 elements, 4.048 mm, f/1

- lens: US10613293B2/embodiment-1
- source: US10613293B2
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.048
- f_number: 1
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has 6 elements
with spherical surfaces only. The focal length is 4.048 mm at f/1.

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
| 1 | 1.998 | 0.423 | 1.5449 / 55.93 | element 1 |
| 2 | 6.572 | 0.038 | air |  |
| 3 | 3.145 | 0.22 | 1.6397 / 23.53 | element 2 |
| 4 | 2.841 | 0.321 | air |  |
| 5 | -4.331 | 0.21 | 1.9229 / 18.9 | element 3 |
| 6 | -13.223 | 0.099 | air |  |
| 7 | 4.995 | 0.494 | 1.5352 / 56.09 | element 4 |
| 8 | -17.238 | 0.74 | air |  |
| 9 | 10.23 | 0.752 | 1.5352 / 56.09 | element 5 |
| 10 | -1.664 | 0.668 | air |  |
| 11 | -1.924 | 0.321 | 1.7292 / 54.68 | element 6 |
| 12 | 4.762 | 0.192 | air |  |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.048 | mm | 0.0162 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The F-number is the one the patent names for the invention as a whole, not next to the table.
