# Camera lens, 7 elements, 4.574 mm

- lens: US9952406B2/table-3
- source: US9952406B2
- example: Table 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.574
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical system". It has 7
elements with spherical surfaces only. The focal length is 4.574 mm.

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
| 1 | 1.95 | 0.378 | 1.544 / 56.1 | element 1 |
| 2 | 3.284 | 0.1 | air |  |
| 3 | 2.921 | 0.4 | 1.544 / 56.1 | element 2 |
| 4 | -8.375 | 0.1 | air |  |
| 5 | -9.516 | 0.22 | 1.639 / 23.2 | element 3 |
| 6 | 4.647 | 0.254 | air |  |
| 7 | 4.611 | 0.35 | 1.639 / 23.2 | element 4 |
| 8 | 4.472 | 0.141 | air |  |
| 9 | -38.36 | 0.367 | 1.544 / 56.1 | element 5 |
| 10 | -3.349 | 0.381 | air |  |
| 11 | -1.934 | 0.311 | 1.639 / 23.2 | element 6 |
| 12 | -1.766 | 0.272 | air |  |
| 13 | -13.212 | 0.902 | 1.534 / 55.7 | element 7 |
| 14 | 2.062 | 0.176 | air |  |
| 15 | infinity | 0.3 | 1.517 / 64.2 |  |
| 16 | infinity | 0.605 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.574 | mm | 0.0183 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 1.076 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
