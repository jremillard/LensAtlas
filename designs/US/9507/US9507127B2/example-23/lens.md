# Camera lens, 7 elements, 4.87 mm

- lens: US9507127B2/example-23
- source: US9507127B2
- example: Example 23, TABLE-US-00023 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.87
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 7
elements with spherical surfaces only. The focal length is 4.87 mm.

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
| 1 | 23.9741 | 0.9 | 1.7725 / 49.6 | element 1 |
| 2 | 4.5328 | 2.2 | air |  |
| 3 | 68.7766 | 2.8999 | 1.9037 / 31.3 | element 2 |
| 4 | -14.8812 | 0.2497 | air |  |
| 5 | 22.8806 | 2 | 1.5316 / 55.5 | element 3 |
| 6 | -9.6486 | 0.2 | air |  |
| 7 | infinity | 0.7498 | air | stop |
| 8 | -7.1168 | 1.0001 | 1.6335 / 23.6 | element 4 |
| 9 | 16.1226 | 0.6 | air |  |
| 10 | 80.6488 | 3 | 1.5316 / 55.5 | element 5 |
| 11 | -5.8923 | 0.1072 | air |  |
| 12 | 5.8806 | 3.75 | 1.618 / 63.3 | element 6 |
| 13 | -8.8513 | 0.9025 | air |  |
| 14 | -4.9121 | 0.8502 | 1.6335 / 23.6 | element 7 |
| 15 | infinity | 0.7 | air |  |
| 16 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 17 | infinity | 2.3499 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.87 | mm | 0.0195 | printed | TABLE-US-00023 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
