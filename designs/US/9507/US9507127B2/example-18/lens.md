# Camera lens, 7 elements, 4.88 mm

- lens: US9507127B2/example-18
- source: US9507127B2
- example: Example 18, TABLE-US-00018 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.88
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 7
elements with spherical surfaces only. The focal length is 4.88 mm.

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
| 1 | 23.0101 | 0.9 | 1.5891 / 61.1 | element 1 |
| 2 | 3.8928 | 2.8 | air |  |
| 3 | -32.6406 | 3.5 | 1.9037 / 31.3 | element 2 |
| 4 | -12.001 | 0.3 | air |  |
| 5 | 13.5021 | 2 | 1.5316 / 55.5 | element 3 |
| 6 | -19.5434 | 0.2 | air |  |
| 7 | infinity | 0.7499 | air | stop |
| 8 | -7.3027 | 1 | 1.6335 / 23.6 | element 4 |
| 9 | 932.6397 | 0.6 | air |  |
| 10 | -88.0895 | 2.8 | 1.5316 / 55.5 | element 5 |
| 11 | -6.926 | 0.1072 | air |  |
| 12 | 5.7834 | 3.8224 | 1.5891 / 61.1 | element 6 |
| 13 | -8.4157 | 0.88 | air |  |
| 14 | -4.9164 | 0.8503 | 1.6335 / 23.6 | element 7 |
| 15 | infinity | 0.7 | air |  |
| 16 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 17 | infinity | 2.78448 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.88 | mm | 0.0195 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
