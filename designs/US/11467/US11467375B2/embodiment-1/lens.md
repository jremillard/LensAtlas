# Camera lens, 7 elements, 4.925 mm, f/1.55

- lens: US11467375B2/embodiment-1
- source: US11467375B2
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.925
- f_number: 1.55
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It has 7
elements with spherical surfaces only. The focal length is 4.925 mm at f/1.55.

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
| 1 | 2.421 | 0.779 | 1.7251 / 56.33 | element 1 |
| 2 | 4.028 | 0.03 | air |  |
| 3 | 3.18 | 0.316 | 2.0892 / 17.74 | element 2 |
| 4 | 2.99 | 0.607 | air |  |
| 5 | 27.701 | 0.344 | 1.6667 / 20.53 | element 3 |
| 6 | 7.459 | 0.062 | air |  |
| 7 | 13.418 | 0.679 | 1.5462 / 55.82 | element 4 |
| 8 | -16.735 | 0.308 | air |  |
| 9 | 4.589 | 0.352 | 1.6407 / 23.82 | element 5 |
| 10 | 2.602 | 0.065 | air |  |
| 11 | 2.372 | 0.438 | 1.5462 / 55.82 | element 6 |
| 12 | 7.321 | 0.215 | air |  |
| 13 | 2.264 | 0.792 | 1.5363 / 55.69 | element 7 |
| 14 | 1.698 | 0.535 | air |  |
| 15 | infinity | 0.21 | 1.5183 / 64.17 |  |
| 16 | infinity | 0.568 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.925 | mm | 0.0197 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The F-number is the one the patent names for the invention as a whole, not next to the table.
