# Camera lens, 6 elements, 4.438 mm

- lens: US9195029B2/table-18
- source: US9195029B2
- example: Table 18, TABLE-US-00018 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.438
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical system". It has 6
elements with spherical surfaces only. The focal length is 4.438 mm.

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
| 1 | infinity | 0.03 | air |  |
| 2 | 2.9776 | 0.653 | 1.547 / 56.1 | element 1 |
| 3 | -6.7918 | 0.155 | air |  |
| 4 | -9.4028 | 0.398 | 1.547 / 56.1 | element 2 |
| 5 | -2.7372 | 0.1 | air |  |
| 6 | -2.6918 | 0.448 | 1.62 / 25.6 | element 3 |
| 7 | -107.9531 | 0.539 | air |  |
| 8 | -1.782 | 0.726 | 1.547 / 56.1 | element 4 |
| 9 | -1.6362 | 0.1 | air |  |
| 10 | 4.7577 | 0.54 | 1.547 / 56.1 | element 5 |
| 11 | 3.0549 | 0.218 | air |  |
| 12 | 1.7245 | 0.772 | 1.547 / 56.1 | element 6 |
| 13 | 1.4507 | 0.405 | air |  |
| 14 | infinity | 0.3 | 1.519 / 64.2 |  |
| 15 | infinity | 0.751 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.43837 | mm | 0.0178 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.88096 | mm | 0.031 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 6.91542 | mm | 0.0553 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.4639 | mm | 0.0357 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 13.2749 | mm | 0.106 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -17.515 | mm | 0.14 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 6182.52 | mm | 49.5 | printed | TABLE-US-00018 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 1.45488 | mm | 0.006 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these:
  `f_element6` (calculated -5507.77). The patent means something else, or the number was misread.
