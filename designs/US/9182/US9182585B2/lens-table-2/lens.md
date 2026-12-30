# Endoscope objective, 7 elements, 1 mm

- lens: US9182585B2/lens-table-2
- source: US9182585B2
- example: Lens table 2, in text.md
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
| 1 | infinity | 0.5069 | 1.883 / 40.76 | element 1 |
| 2 | 1.1077 | 0.4562 | air |  |
| 3 | infinity | 0.2661 | air |  |
| 4 | -2.9644 | 0.7604 | 1.92286 / 18.9 | element 2 |
| 5 | -5.5764 | 0.1267 | air |  |
| 6 | 10.5406 | 0.697 | 1.84666 / 23.78 | element 3 |
| 7 | -4.7006 | 0.4623 | air |  |
| 8 | -8.6485 | 0.3168 | 1.883 / 40.76 | element 4 |
| 9 | -10.078 | 0.0887 | air |  |
| 10 | infinity | 1.0139 | air |  |
| 11 | 23.8606 | 0.7604 | 1.6516 / 58.55 | element 5 |
| 12 | -2.8896 | 0.038 | air |  |
| 13 | infinity | 0.0887 | air |  |
| 14 | 3.3217 | 1.0773 | 1.58913 / 61.14 | element 6 |
| 15 | -2.1127 | 0.4436 | 1.92286 / 18.9 | element 7 |
| 16 | -6.0136 | 0.1267 | air |  |
| 17 | infinity | 0.038 | air |  |
| 18 | infinity | 0.7604 | 1.518 / 75 |  |
| 19 | infinity | 0.5235 | air |  |
| 20 | infinity | 0.8872 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.0127 | 1.513 / 63.01 |  |
| 22 | infinity | 0.8872 | 1.506 / 60 | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Lens table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
