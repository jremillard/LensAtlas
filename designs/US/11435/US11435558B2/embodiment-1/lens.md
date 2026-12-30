# Camera lens, 7 elements, 4.847 mm, f/1

- lens: US11435558B2/embodiment-1
- source: US11435558B2
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.847
- f_number: 1
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It has 7
elements with spherical surfaces only. The focal length is 4.847 mm at f/1.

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
| 1 | 2.502 | 0.805 | 1.7893 / 50 | element 1 |
| 2 | 3.767 | 0.048 | air |  |
| 3 | 3.106 | 0.353 | 1.5468 / 55.81 | element 2 |
| 4 | 4.171 | 0.561 | air |  |
| 5 | 27.001 | 0.329 | 1.6667 / 20.53 | element 3 |
| 6 | 7.101 | 0.11 | air |  |
| 7 | 195.344 | 0.341 | 1.6555 / 21.44 | element 4 |
| 8 | 14.464 | 0.09 | air |  |
| 9 | 3.679 | 0.37 | 1.8066 / 45.53 | element 5 |
| 10 | 2.407 | 0.06 | air |  |
| 11 | 2.383 | 0.45 | 1.5462 / 55.82 | element 6 |
| 12 | 7.833 | 0.075 | air |  |
| 13 | 2.085 | 0.875 | 1.5363 / 55.69 | element 7 |
| 14 | 2.554 | 0.535 | air |  |
| 15 | infinity | 0.21 | 1.5183 / 64.17 |  |
| 16 | infinity | 0.856 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.847 | mm | 0.0194 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The F-number is the one the patent names for the invention as a whole, not next to the table.
