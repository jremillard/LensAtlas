# Camera lens, 7 elements, 4.386 mm

- lens: US9952406B2/table-5
- source: US9952406B2
- example: Table 5, TABLE-US-00005 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.386
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical system". It has 7
elements with spherical surfaces only. The focal length is 4.386 mm.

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
| 1 | 2.186 | 0.368 | 1.544 / 56.1 | element 1 |
| 2 | 4.26 | 0.1 | air |  |
| 3 | 2.946 | 0.423 | 1.544 / 56.1 | element 2 |
| 4 | -5.824 | 0.1 | air |  |
| 5 | -6.306 | 0.24 | 1.639 / 23.2 | element 3 |
| 6 | 4.638 | 0.3 | air |  |
| 7 | 13.116 | 0.318 | 1.639 / 23.2 | element 4 |
| 8 | -83.608 | 0.102 | air |  |
| 9 | -4.616 | 0.3 | 1.544 / 56.1 | element 5 |
| 10 | -4.751 | 0.112 | air |  |
| 11 | -3.645 | 0.537 | 1.544 / 56.1 | element 6 |
| 12 | -1.619 | 0.691 | air |  |
| 13 | -5.209 | 0.493 | 1.534 / 55.7 | element 7 |
| 14 | 2.039 | 0.166 | air |  |
| 15 | infinity | 0.3 | 1.517 / 64.2 |  |
| 16 | infinity | 0.614 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.3862 | mm | 0.0175 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 1.066 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf`
  (calculated 1.08164). The patent means something else, or the number was misread.
