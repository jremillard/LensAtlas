# Camera lens, 7 elements, 2.53 mm

- lens: US10627607B2/embodiment-5
- source: US10627607B2
- example: Embodiment 5, TABLE-US-00009 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.53
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electronics Co., Ltd. from the patent "Optical lens assembly and electronic
apparatus including the same". It has 7 elements with spherical surfaces only. The focal length is
2.53 mm.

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
| 1 | 54.015 | 1.476 | 1.5441 / 56.09 | element 1 |
| 2 | 4.555 | 2.736 | air |  |
| 3 | -6.273 | 2.852 | 1.6142 / 25.59 | element 2 |
| 4 | -4.266 | 0.158 | air |  |
| 5 | 3.671 | 1.336 | 1.5441 / 56.09 | element 3 |
| 6 | 10.188 | 0.34 | air |  |
| 7 | infinity | 0.028 | air | stop in the patent, stop |
| 8 | 5.437 | 0.952 | 1.5441 / 56.09 | element 4 |
| 9 | -2.143 | 0.049 | air |  |
| 10 | -1.829 | 0.591 | 1.65038 / 21.52 | element 5 |
| 11 | -13.784 | 0.23 | air |  |
| 12 | 4.859 | 1.07 | 1.5311 / 55.9 | element 6 |
| 13 | -4.922 | 0.172 | air |  |
| 14 | 7.296 | 0.941 | 1.5348 / 55.71 | element 7 |
| 15 | 1.751 | 0.38 | air |  |
| 16 | infinity | 0.11 | 1.5168 / 64.2 |  |
| 17 | infinity | 0.505 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.53 | mm | 0.0101 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
