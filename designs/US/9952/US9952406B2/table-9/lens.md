# Camera lens, 7 elements, 4.4 mm

- lens: US9952406B2/table-9
- source: US9952406B2
- example: Table 9, TABLE-US-00009 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.4
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical system". It has 7
elements with spherical surfaces only. The focal length is 4.4 mm.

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
| 1 | 1.931 | 0.367 | 1.544 / 56.1 | element 1 |
| 2 | 2.993 | 0.103 | air |  |
| 3 | 2.75 | 0.411 | 1.544 / 56.1 | element 2 |
| 4 | -11.262 | 0.1 | air |  |
| 5 | -13.547 | 0.24 | 1.639 / 23.2 | element 3 |
| 6 | 4.743 | 0.219 | air |  |
| 7 | 3.212 | 0.285 | 1.544 / 56.1 | element 4 |
| 8 | 4.233 | 0.33 | air |  |
| 9 | -6.818 | 0.371 | 1.544 / 56.1 | element 5 |
| 10 | -2.855 | 0.138 | air |  |
| 11 | -2.675 | 0.428 | 1.639 / 23.2 | element 6 |
| 12 | -2.329 | 0.323 | air |  |
| 13 | 14.684 | 0.674 | 1.534 / 55.7 | element 7 |
| 14 | 1.55 | 0.213 | air |  |
| 15 | infinity | 0.3 | 1.517 / 64.2 |  |
| 16 | infinity | 0.61 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.4 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 1.113 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf`
  (calculated 1.124). The patent means something else, or the number was misread.
