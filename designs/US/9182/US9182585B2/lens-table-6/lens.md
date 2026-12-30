# Endoscope objective, 9 elements, 1 mm

- lens: US9182585B2/lens-table-6
- source: US9182585B2
- example: Lens table 6, in text.md
- type: endoscope objective
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by OLYMPUS CORPORATION from the patent "Endoscope objective lens". It has 9
elements with spherical surfaces only. The focal length is 1 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.6278 | 1.883 / 40.76 | element 1 |
| 2 | 2.0066 | 0.6489 | air |  |
| 3 | infinity | 0.0471 | air |  |
| 4 | infinity | 0.9417 | 1.518 / 75 |  |
| 5 | infinity | 0.1473 | air |  |
| 6 | -36.9819 | 0.7582 | 1.883 / 40.76 | element 2 |
| 7 | 2.493 | 0.4976 | air |  |
| 8 | -7.9998 | 0.609 | 1.92286 / 18.9 | element 3 |
| 9 | -3.2815 | 0.5733 | air |  |
| 10 | -5.6123 | 0.624 | 1.51633 / 64.14 | element 4 |
| 11 | -6.9299 | 1.4464 | air |  |
| 12 | infinity | 0.0471 | air |  |
| 13 | -15.5514 | 0.8969 | 1.84666 / 23.78 | element 5 |
| 14 | -1.3261 | 0.3924 | 2.0033 / 28.27 | element 6 |
| 15 | -4.7763 | 0.0314 | air |  |
| 16 | infinity | 0.0471 | air |  |
| 17 | 22.597 | 0.8137 | 1.48749 / 70.23 | element 7 |
| 18 | -2.3801 | 0.0471 | air |  |
| 19 | 15.69 | 0.9006 | 1.58913 / 61.14 | element 8 |
| 20 | -2.0398 | 0.4708 | 1.92286 / 18.9 | element 9 |
| 21 | -5.9644 | 0.4377 | air |  |
| 22 | infinity | 0.0471 | air |  |
| 23 | infinity | 5.1529 | 1.72916 / 54.68 |  |
| 24 | infinity | 1.2712 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Lens table 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
