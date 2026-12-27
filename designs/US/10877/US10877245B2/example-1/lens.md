# Camera lens, 4 elements, 10.689 mm

- lens: US10877245B2/example-1
- source: US10877245B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.689
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system". It
has 4 elements with spherical surfaces only. The focal length is 10.689 mm.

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
| 1 | 3.254501135 | 1.134841384 | 1.5441 / 56.11 | element 1 |
| 2 | -152.590894 | 0.030001661 | air |  |
| 3 | 4.820975086 | 0.900080445 | 1.6349 / 23.97 | element 2 |
| 4 | 2.048937542 | 0.960625226 | air |  |
| 5 | -2.46741293 | 0.817889534 | 1.6144 / 25.95 | element 3 |
| 6 | -3.11220229 | 0.030892447 | air |  |
| 7 | 3.323254281 | 0.700000126 | 1.5441 / 56.11 | element 4 |
| 8 | 5.614984106 | 0.967508944 | air |  |
| 9 | infinity | 0.11 | 1.5167 / 64.17 |  |
| 10 | infinity | 5.72105725 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.6893 | mm | 0.0428 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
