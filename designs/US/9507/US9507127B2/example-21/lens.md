# Camera lens, 7 elements, 4.86 mm

- lens: US9507127B2/example-21
- source: US9507127B2
- example: Example 21, TABLE-US-00021 in text.md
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
| 1 | 23.0107 | 0.9 | 1.5891 / 61.1 | element 1 |
| 2 | 3.892 | 2.8 | air |  |
| 3 | -32.8917 | 3.4999 | 1.9037 / 31.3 | element 2 |
| 4 | -11.2358 | 0.2498 | air |  |
| 5 | 15.2373 | 2.229 | 1.5316 / 55.5 | element 3 |
| 6 | -16.4751 | 0.2 | air |  |
| 7 | infinity | 0.7499 | air | stop |
| 8 | -6.2629 | 1 | 1.6335 / 23.6 | element 4 |
| 9 | -431.2715 | 0.6 | air |  |
| 10 | -102.6868 | 3 | 1.5316 / 55.5 | element 5 |
| 11 | -6.6037 | 0.1072 | air |  |
| 12 | 5.9824 | 4.0121 | 1.5891 / 61.1 | element 6 |
| 13 | -8.4581 | 0.88 | air |  |
| 14 | -5.116 | 0.8502 | 1.6335 / 23.6 | element 7 |
| 15 | infinity | 0.7 | air |  |
| 16 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 17 | infinity | 2.76234 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.86 | mm | 0.0194 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
