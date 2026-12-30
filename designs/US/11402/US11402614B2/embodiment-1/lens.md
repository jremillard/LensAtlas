# Camera lens, 6 elements, 3.114 mm, f/2.2

- lens: US11402614B2/embodiment-1
- source: US11402614B2
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.114
- f_number: 2.2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It has 6
elements with spherical surfaces only. The focal length is 3.114 mm at f/2.2.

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
| 1 | 1.168 | 0.595 | 1.5444 / 56.06 | element 1 |
| 2 | -44.85 | 0.068 | air |  |
| 3 | -10.307 | 0.199 | 2.6 / 19.24 | element 2 |
| 4 | 5.003 | 0.157 | air |  |
| 5 | -3397.361 | 0.173 | 1.615 / 25.96 | element 3 |
| 6 | -10257.95 | 0.201 | air |  |
| 7 | 2.928 | 0.166 | 1.6497 / 21.45 | element 4 |
| 8 | -3703.468 | 0.288 | air |  |
| 9 | 2.807 | 0.357 | 1.5444 / 56.06 | element 5 |
| 10 | -7.557 | 0.592 | air |  |
| 11 | -3.435 | 0.332 | 1.5352 / 56.11 | element 6 |
| 12 | 1.656 | 0.2 | air |  |
| 13 | infinity | 0.11 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.336 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.114 | mm | 0.0125 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The F-number is the one the patent names for the invention as a whole, not next to the table.
