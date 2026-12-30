# Endoscope objective, 4 elements, 1 mm

- lens: US6855110B2/lens-table-1
- source: US6855110B2
- example: Lens table 1, in text.md
- type: endoscope objective
- elements: 4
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

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Endoscope apparatus". It has 4
elements with spherical surfaces only. The focal length is 1 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.04381 | 1.883 / 40.78 | element 1 |
| 2 | 0.8436 | 0.2409 | air |  |
| 3 | infinity | 0.4275 | air |  |
| 4 | 1.9713 | 0.6727 | 1.84666 / 23.78 | element 2 |
| 5 | 0.9857 | 1.3142 | 1.51633 / 64.14 | element 3 |
| 6 | -1.3015 | 0.7051 | air |  |
| 7 | infinity | 0.1095 | air | stop |
| 8 | 2.2431 | 0.8785 | 1.788 / 47.37 | element 4 |
| 9 | infinity | 0.0329 | air |  |
| 10 | infinity | 1.3142 | 1.514 / 75 |  |
| 11 | infinity | 0.0329 | air |  |
| 12 | infinity | 0.4381 | 1.883 / 40.76 |  |
| 13 | infinity | 0.219 | air |  |
| 14 | infinity | 0.8761 | 1.883 / 40.76 |  |
| 15 | infinity | 0.3286 | 1.497 / 81.61 |  |
| 16 | infinity | 0.0329 | air | to the image |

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
