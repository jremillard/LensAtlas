# Camera lens, 6 elements, 4.128 mm, f/1

- lens: US10209492B1/embodiment-1
- source: US10209492B1
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.128
- f_number: 1
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by AAC TECHNOLOGIES PTE. LTD. from the patent "Camera optical lens". It has 6 elements
with spherical surfaces only. The focal length is 4.128 mm at f/1.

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
| 1 | 1.896 | 0.417 | 1.535 / 56.3 | element 1 |
| 2 | 2.366 | 0.098 | air |  |
| 3 | 2.268 | 0.489 | 1.514 / 56.8 | element 2 |
| 4 | 5.109 | 0.272 | air |  |
| 5 | -1071.594 | 0.219 | 1.705584 / 23.1 | element 3 |
| 6 | -148.915 | 0.294 | air |  |
| 7 | -2.733 | 0.539 | 1.53 / 68.7 | element 4 |
| 8 | -1.545 | 0.049 | air |  |
| 9 | -2.97 | 0.25 | 1.614 / 25.6 | element 5 |
| 10 | -26.006 | 0.243 | air |  |
| 11 | 2.102 | 1.096 | 1.708107 / 42.32 | element 6 |
| 12 | 1.876 | 0.648 | air |  |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.623 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.128 | mm | 0.0165 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The F-number is the one the patent names for the invention as a whole, not next to the table.
