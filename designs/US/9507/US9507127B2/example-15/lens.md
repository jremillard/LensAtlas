# Camera lens, 7 elements, 4.7 mm

- lens: US9507127B2/example-15
- source: US9507127B2
- example: Example 15, TABLE-US-00015 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.7
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 7
elements with spherical surfaces only. The focal length is 4.7 mm.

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
| 1 | 23.2458 | 1.196 | 1.5891 / 61.1 | element 1 |
| 2 | 3.6265 | 2.5171 | air |  |
| 3 | -14.5774 | 3.5001 | 1.9037 / 31.3 | element 2 |
| 4 | -7.5244 | 0.291 | air |  |
| 5 | 12.7833 | 2.7 | 1.5316 / 55.5 | element 3 |
| 6 | -9.6384 | 0.2 | air |  |
| 7 | infinity | 0.7499 | air | stop |
| 8 | -6.971 | 0.8 | 1.6335 / 23.6 | element 4 |
| 9 | 8.4963 | 0.6 | air |  |
| 10 | 20.5762 | 3 | 1.5316 / 55.5 | element 5 |
| 11 | -8.4978 | 0.1072 | air |  |
| 12 | 6.6165 | 3.85 | 1.5891 / 61.1 | element 6 |
| 13 | -9.8612 | 0.9829 | air |  |
| 14 | -11.8091 | 0.8502 | 1.6335 / 23.6 | element 7 |
| 15 | infinity | 0.7 | air |  |
| 16 | infinity | 1 | 1.5168 / 64.2 |  |
| 17 | infinity | 2.29905 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.7 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
