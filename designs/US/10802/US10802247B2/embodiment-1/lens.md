# Camera lens, 6 elements, 4.176 mm, f/2

- lens: US10802247B2/embodiment-1
- source: US10802247B2
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.176
- f_number: 2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It has 6
elements with spherical surfaces only. The focal length is 4.176 mm at f/2.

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
| 1 | 1.857 | 0.41 | 1.6955 / 56.3 | element 1 |
| 2 | 2.674 | 0.267 | air |  |
| 3 | 3.497 | 0.412 | 1.514 / 56.8 | element 2 |
| 4 | 6.768 | 0.27 | air |  |
| 5 | -1401.035 | 0.264 | 1.6713 / 20.5 | element 3 |
| 6 | -398.688 | 0.205 | air |  |
| 7 | -3.013 | 0.556 | 1.7057 / 56.55 | element 4 |
| 8 | -1.634 | 0.079 | air |  |
| 9 | -1.494 | 0.25 | 1.614 / 25.6 | element 5 |
| 10 | -4.131 | 0.278 | air |  |
| 11 | 1.64 | 1.01 | 1.5045 / 34.86 | element 6 |
| 12 | 1.7 | 0.649 | air |  |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.634 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.176 | mm | 0.0167 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The F-number is the one the patent names for the invention as a whole, not next to the table.
