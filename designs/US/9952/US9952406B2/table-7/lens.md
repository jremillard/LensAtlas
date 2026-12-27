# Camera lens, 7 elements, 4.294 mm

- lens: US9952406B2/table-7
- source: US9952406B2
- example: Table 7, TABLE-US-00007 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.294
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical system". It has 7
elements with spherical surfaces only. The focal length is 4.294 mm.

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
| 1 | 1.957 | 0.369 | 1.544 / 56.1 | element 1 |
| 2 | 3.273 | 0.1 | air |  |
| 3 | 2.922 | 0.395 | 1.544 / 56.1 | element 2 |
| 4 | -9.89 | 0.1 | air |  |
| 5 | -11.571 | 0.24 | 1.639 / 23.2 | element 3 |
| 6 | 4.736 | 0.204 | air |  |
| 7 | 3.225 | 0.301 | 1.544 / 56.1 | element 4 |
| 8 | 4.458 | 0.292 | air |  |
| 9 | -6.636 | 0.388 | 1.544 / 56.1 | element 5 |
| 10 | -2.827 | 0.091 | air |  |
| 11 | -2.549 | 0.402 | 1.639 / 23.2 | element 6 |
| 12 | -2.415 | 0.255 | air |  |
| 13 | 7.668 | 0.824 | 1.534 / 55.7 | element 7 |
| 14 | 1.542 | 0.238 | air |  |
| 15 | infinity | 0.3 | 1.517 / 64.2 |  |
| 16 | infinity | 0.609 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.294 | mm | 0.0172 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 1.138 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf`
  (calculated 1.15096). The patent means something else, or the number was misread.
