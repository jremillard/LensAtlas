# Camera lens, 7 elements, 4.86 mm

- lens: US9507127B2/example-6
- source: US9507127B2
- example: Example 6, TABLE-US-00006 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.86
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 7
elements with spherical surfaces only. The focal length is 4.86 mm.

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
| 1 | 21.1263 | 1.2289 | 1.883 / 40.8 | element 1 |
| 2 | 3.9064 | 1.8493 | air |  |
| 3 | -268.58 | 2.6042 | 1.9229 / 20.9 | element 2 |
| 4 | -11.0433 | 0.2496 | air |  |
| 5 | 11.821 | 3.7999 | 1.618 / 63.3 | element 3 |
| 6 | -6.2233 | 0.2 | air |  |
| 7 | infinity | 0.6999 | air | stop |
| 8 | -16.955 | 0.8926 | 1.9229 / 18.9 | element 4 |
| 9 | 8.1639 | 0.7 | air |  |
| 10 | -18.5875 | 3 | 1.8061 / 40.9 | element 5 |
| 11 | -6.6535 | 0.1072 | air |  |
| 12 | 6.8502 | 3.1999 | 1.618 / 63.3 | element 6 |
| 13 | -6.5074 | 0.8866 | air |  |
| 14 | -4.8272 | 0.8502 | 1.6727 / 32.1 | element 7 |
| 15 | infinity | 0.7 | air |  |
| 16 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 17 | infinity | 2.2046 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.86 | mm | 0.0194 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
