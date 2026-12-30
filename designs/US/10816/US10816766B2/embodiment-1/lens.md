# Camera lens, 6 elements, 4.225 mm, f/1

- lens: US10816766B2/embodiment-1
- source: US10816766B2
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.225
- f_number: 1
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It has 6
elements with spherical surfaces only. The focal length is 4.225 mm at f/1.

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
| 1 | 1.871 | 0.355 | 1.7435 / 56.3 | element 1 |
| 2 | 2.262 | 0.197 | air |  |
| 3 | 2.504 | 0.44 | 1.514 / 56.8 | element 2 |
| 4 | 5.446 | 0.34 | air |  |
| 5 | -1932.884 | 0.259 | 1.6056 / 20.02 | element 3 |
| 6 | -373.187 | 0.2 | air |  |
| 7 | -2.836 | 0.55 | 1.53 / 69.99 | element 4 |
| 8 | -1.495 | 0.048 | air |  |
| 9 | -1.916 | 0.25 | 1.614 / 25.6 | element 5 |
| 10 | -9.511 | 0.204 | air |  |
| 11 | 1.616 | 1.229 | 1.4874 / 43.05 | element 6 |
| 12 | 1.852 | 0.621 | air |  |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.601 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.225 | mm | 0.0169 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The F-number is the one the patent names for the invention as a whole, not next to the table.
