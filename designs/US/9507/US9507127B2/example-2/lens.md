# Camera lens, 7 elements, 4.89 mm

- lens: US9507127B2/example-2
- source: US9507127B2
- example: Example 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.89
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 7
elements with spherical surfaces only. The focal length is 4.89 mm.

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
| 1 | 22.9171 | 0.8999 | 1.8348 / 42.7 | element 1 |
| 2 | 3.7817 | 2.0863 | air |  |
| 3 | 402.1602 | 2.7 | 1.6889 / 31.1 | element 2 |
| 4 | -7.3284 | 0.2497 | air |  |
| 5 | 29.8443 | 3.4499 | 1.618 / 63.3 | element 3 |
| 6 | -6.5019 | 0.2 | air |  |
| 7 | infinity | 0.7499 | air | stop |
| 8 | -8.6828 | 0.7999 | 1.8052 / 25.4 | element 4 |
| 9 | 9.3477 | 0.6 | air |  |
| 10 | -89.1771 | 2.8653 | 1.6935 / 53.2 | element 5 |
| 11 | -6.6544 | 0.1072 | air |  |
| 12 | 7.5575 | 3.5 | 1.618 / 63.3 | element 6 |
| 13 | -7.2865 | 1.0315 | air |  |
| 14 | -5.1335 | 0.8502 | 1.7847 / 26.3 | element 7 |
| 15 | -20 | 0.7 | air |  |
| 16 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 17 | infinity | 3.07701 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.89 | mm | 0.0196 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
