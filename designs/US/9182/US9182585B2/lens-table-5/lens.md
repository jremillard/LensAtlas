# Endoscope objective, 7 elements, 1 mm

- lens: US9182585B2/lens-table-5
- source: US9182585B2
- example: Lens table 5, in text.md
- type: endoscope objective
- elements: 7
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

An endoscope objective by OLYMPUS CORPORATION from the patent "Endoscope objective lens". It has 7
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
| 1 | infinity | 0.2516 | 1.883 / 40.76 | element 1 |
| 2 | 0.7628 | 0.6775 | air |  |
| 3 | infinity | 0.0841 | air |  |
| 4 | -4.322 | 0.3485 | 1.883 / 40.76 | element 2 |
| 5 | -2.3317 | 0.2914 | air |  |
| 6 | -1.529 | 0.4841 | 1.883 / 40.76 | element 3 |
| 7 | -1.341 | 0.2509 | air |  |
| 8 | -14.1643 | 0.3607 | 1.883 / 40.76 | element 4 |
| 9 | -17.2905 | 0.1895 | air |  |
| 10 | infinity | 0.5222 | air |  |
| 11 | 2.1889 | 0.6225 | 1.51823 / 58.9 | element 5 |
| 12 | -4.1376 | 0.3633 | air |  |
| 13 | 5.2905 | 1.0154 | 1.48749 / 70.23 | element 6 |
| 14 | -1.1207 | 0.3145 | 1.92286 / 18.9 | element 7 |
| 15 | -2.9312 | 0.0629 | air |  |
| 16 | infinity | 0.3899 | 1.514 / 75 |  |
| 17 | infinity | 0.0377 | air |  |
| 18 | infinity | 0.3899 | 1.523 / 58.5 |  |
| 19 | infinity | 0.506 | air |  |
| 20 | infinity | 0.6289 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.0126 | 1.513 / 63.01 |  |
| 22 | infinity | 0.3773 | 1.506 / 60 | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Lens table 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
