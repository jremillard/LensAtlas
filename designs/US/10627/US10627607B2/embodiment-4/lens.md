# Camera lens, 8 elements, 2.1 mm

- lens: US10627607B2/embodiment-4
- source: US10627607B2
- example: Embodiment 4, TABLE-US-00007 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.1
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electronics Co., Ltd. from the patent "Optical lens assembly and electronic
apparatus including the same". It has 8 elements with spherical surfaces only. The focal length is
2.1 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 126.554 | 1.08 | 1.5441 / 56.09 | element 1 |
| 2 | 4.401 | 3.436 | air |  |
| 3 | -6.881 | 1.668 | 1.65038 / 21.52 | element 2 |
| 4 | -87.673 | 0.1 | air |  |
| 5 | -198.122 | 1.494 | 1.63493 / 23.89 | element 3 |
| 6 | -5.977 | 0.215 | air |  |
| 7 | 2.797 | 1.243 | 1.5441 / 56.09 | element 4 |
| 8 | 24.952 | 0.393 | air |  |
| 9 | infinity | 0.266 | air | stop in the patent, stop |
| 10 | 11.087 | 1.196 | 1.5441 / 56.09 | element 5 |
| 11 | -2.221 | 0.025 | air |  |
| 12 | -2.014 | 0.28 | 1.65038 / 21.52 | element 6 |
| 13 | 21.007 | 0.102 | air |  |
| 14 | 4.236 | 0.893 | 1.5348 / 55.71 | element 7 |
| 15 | -3.81 | 0.05 | air |  |
| 16 | 2.858 | 0.864 | 1.5348 / 55.71 | element 8 |
| 17 | 1.351 | 0.38 | air |  |
| 18 | infinity | 0.11 | 1.5168 / 64.2 |  |
| 19 | infinity | 0.525 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.1 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -8.41 | mm | 0.0673 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 9.68 | mm | 0.0774 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.68 | mm | 0.0454 | printed | TABLE-US-00007 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.51 | mm | 0.0281 | printed | TABLE-US-00007 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.81 | mm | 0.0225 | printed | TABLE-US-00007 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 3.9 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -5.99 | mm | 0.0479 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
