# Endoscope objective, 7 elements, 1 mm

- lens: US9182585B2/lens-table-1
- source: US9182585B2
- example: Lens table 1, in text.md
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
| 1 | infinity | 0.6238 | 1.883 / 40.76 | element 1 |
| 2 | 1.3366 | 0.5758 | air |  |
| 3 | infinity | 0.093 | air |  |
| 4 | -15.4125 | 0.452 | 1.883 / 40.76 | element 2 |
| 5 | 3.0857 | 0.2676 | air |  |
| 6 | 4.6793 | 1.0834 | 1.69895 / 30.13 | element 3 |
| 7 | -2.6759 | 0.5759 | air |  |
| 8 | -21.7597 | 0.3899 | 1.883 / 40.76 | element 4 |
| 9 | -28.0944 | 0.2651 | air |  |
| 10 | infinity | 1.1697 | air |  |
| 11 | infinity | 0.739 | 1.6968 / 55.53 | element 5 |
| 12 | -3.1521 | 0.0312 | air |  |
| 13 | infinity | 0.0468 | air |  |
| 14 | 4.278 | 1.2638 | 1.6516 / 58.55 | element 6 |
| 15 | -1.9266 | 0.4679 | 1.92286 / 18.9 | element 7 |
| 16 | -5.2633 | 0.078 | air |  |
| 17 | infinity | 0.0468 | air |  |
| 18 | infinity | 0.9357 | 1.518 / 75 |  |
| 19 | infinity | 0.6263 | air |  |
| 20 | infinity | 0.7798 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.0156 | 1.513 / 63.01 |  |
| 22 | infinity | 0.7798 | 1.506 / 60 | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Lens table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
