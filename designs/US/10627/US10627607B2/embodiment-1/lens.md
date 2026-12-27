# Camera lens, 8 elements, 2.19 mm

- lens: US10627607B2/embodiment-1
- source: US10627607B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.19
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electronics Co., Ltd. from the patent "Optical lens assembly and electronic
apparatus including the same". It has 8 elements with spherical surfaces only. The focal length is
2.19 mm.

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
| 1 | -169.354 | 1.053 | 1.5441 / 56.09 | element 1 |
| 2 | 4.435 | 3.531 | air |  |
| 3 | -6.685 | 2.466 | 1.65038 / 21.52 | element 2 |
| 4 | -12.773 | 0.174 | air |  |
| 5 | -12.163 | 1.102 | 1.63493 / 23.89 | element 3 |
| 6 | -6.863 | 0.1 | air |  |
| 7 | 2.489 | 1.672 | 1.58916 / 60.62 | element 4 |
| 8 | 22.542 | 0.442 | air |  |
| 9 | infinity | 0.243 | air | stop in the patent, stop |
| 10 | 74.86 | 0.867 | 1.5441 / 56.09 | element 5 |
| 11 | -1.78 | 0.032 | air |  |
| 12 | -1.603 | 0.351 | 1.65038 / 21.52 | element 6 |
| 13 | -23.738 | 0.202 | air |  |
| 14 | 4.814 | 1.161 | 1.5348 / 55.71 | element 7 |
| 15 | -3.102 | 0.05 | air |  |
| 16 | 4.076 | 0.608 | 1.5348 / 55.71 | element 8 |
| 17 | 1.395 | 0.38 | air |  |
| 18 | infinity | 0.11 | 1.5168 / 64.2 |  |
| 19 | infinity | 0.523 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.19 | mm | 0.00876 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -7.93 | mm | 0.0634 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 22.95 | mm | 0.184 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.61 | mm | 0.0369 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.21 | mm | 0.0257 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.66 | mm | 0.0213 | printed | TABLE-US-00001 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 3.72 | mm | 0.0298 | printed | TABLE-US-00001 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -4.31 | mm | 0.0345 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
