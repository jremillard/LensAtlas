# Camera lens, 6 elements, 4.122 mm, f/1

- lens: US10578835B2/embodiment-1
- source: US10578835B2
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.122
- f_number: 1
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has 6 elements
with spherical surfaces only. The focal length is 4.122 mm at f/1.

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
| 1 | 1.853 | 0.417 | 1.661 / 56.3 | element 1 |
| 2 | 2.395 | 0.254 | air |  |
| 3 | 3.914 | 0.598 | 1.7378 / 56.8 | element 2 |
| 4 | 9.734 | 0.27 | air |  |
| 5 | -1440.387 | 0.246 | 1.7099 / 21 | element 3 |
| 6 | -1440.489 | 0.212 | air |  |
| 7 | -2.959 | 0.542 | 1.53 / 56.25 | element 4 |
| 8 | -1.465 | 0.047 | air |  |
| 9 | -1.476 | 0.25 | 1.614 / 25.6 | element 5 |
| 10 | -4.942 | 0.192 | air |  |
| 11 | 1.503 | 0.988 | 1.5893 / 38.4 | element 6 |
| 12 | 1.655 | 0.647 | air |  |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.63 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.122 | mm | 0.0165 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The F-number is the one the patent names for the invention as a whole, not next to the table.
