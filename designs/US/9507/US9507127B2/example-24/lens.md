# Camera lens, 7 elements, 4.82 mm

- lens: US9507127B2/example-24
- source: US9507127B2
- example: Example 24, TABLE-US-00024 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.82
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 7
elements with spherical surfaces only. The focal length is 4.82 mm.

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
| 1 | 23.1852 | 0.9 | 1.7725 / 49.6 | element 1 |
| 2 | 5.2118 | 2.2 | air |  |
| 3 | 181.7894 | 3.3001 | 1.9037 / 31.3 | element 2 |
| 4 | -13.3226 | 0.2497 | air |  |
| 5 | 19.1714 | 3.5893 | 1.5316 / 55.5 | element 3 |
| 6 | -28.7537 | 0.2 | air |  |
| 7 | infinity | 0.6999 | air | stop |
| 8 | -7.2635 | 0.8 | 1.6335 / 23.6 | element 4 |
| 9 | 17.258 | 0.6 | air |  |
| 10 | 272.1485 | 2.8007 | 1.5316 / 55.5 | element 5 |
| 11 | -4.7814 | 0.1072 | air |  |
| 12 | 5.9164 | 3.75 | 1.618 / 63.3 | element 6 |
| 13 | -9.044 | 0.88 | air |  |
| 14 | -4.8863 | 0.8502 | 1.6335 / 23.6 | element 7 |
| 15 | infinity | 0.7 | air |  |
| 16 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 17 | infinity | 2.12778 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.82 | mm | 0.0193 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
