# Camera lens, 6 elements, 4.13 mm, f/1

- lens: US10816767B2/embodiment-1
- source: US10816767B2
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.13
- f_number: 1
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It has 6
elements with spherical surfaces only. The focal length is 4.13 mm at f/1.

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
| 1 | 1.85 | 0.377 | 1.6575 / 56.3 | element 1 |
| 2 | 2.376 | 0.256 | air |  |
| 3 | 3.998 | 0.707 | 1.7294 / 56.8 | element 2 |
| 4 | 11.337 | 0.279 | air |  |
| 5 | -1243.219 | 0.199 | 1.6456 / 21 | element 3 |
| 6 | -1243.297 | 0.218 | air |  |
| 7 | -2.978 | 0.519 | 1.53 / 54.38 | element 4 |
| 8 | -1.47 | 0.047 | air |  |
| 9 | -1.496 | 0.265 | 1.614 / 25.6 | element 5 |
| 10 | -5.388 | 0.177 | air |  |
| 11 | 1.507 | 0.981 | 1.6047 / 39.16 | element 6 |
| 12 | 1.647 | 0.646 | air |  |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.63 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.13 | mm | 0.0165 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The F-number is the one the patent names for the invention as a whole, not next to the table.
