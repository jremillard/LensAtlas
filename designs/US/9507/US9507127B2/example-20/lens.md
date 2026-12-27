# Camera lens, 7 elements, 4.84 mm

- lens: US9507127B2/example-20
- source: US9507127B2
- example: Example 20, TABLE-US-00020 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.84
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 7
elements with spherical surfaces only. The focal length is 4.84 mm.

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
| 1 | 23.0256 | 0.8999 | 1.5891 / 61.1 | element 1 |
| 2 | 3.867 | 2.8 | air |  |
| 3 | -32.178 | 3.5 | 1.9037 / 31.3 | element 2 |
| 4 | -10.9554 | 0.2497 | air |  |
| 5 | 17.1151 | 1.9999 | 1.5316 / 55.5 | element 3 |
| 6 | -25.1569 | 0.2 | air |  |
| 7 | infinity | 0.7 | air | stop |
| 8 | -7.7971 | 0.7999 | 1.6335 / 23.6 | element 4 |
| 9 | -536.5356 | 0.6 | air |  |
| 10 | -106.2558 | 2.8 | 1.5316 / 55.5 | element 5 |
| 11 | -7.4427 | 0.1072 | air |  |
| 12 | 6.1027 | 3.75 | 1.618 / 63.3 | element 6 |
| 13 | -8.6584 | 1 | air |  |
| 14 | -5.2196 | 0.9001 | 1.6335 / 23.6 | element 7 |
| 15 | infinity | 0.7 | air |  |
| 16 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 17 | infinity | 2.84152 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.84 | mm | 0.0194 | printed | TABLE-US-00020 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
