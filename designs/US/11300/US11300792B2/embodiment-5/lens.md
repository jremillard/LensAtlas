# Camera lens, 5 elements, 16.9 mm

- lens: US11300792B2/embodiment-5
- source: US11300792B2
- example: Embodiment 5, TABLE-US-00005 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.9
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Shenzhen Nade Optical Co., Ltd from the patent "Eyepiece optical system and
head-mounted display". It has 5 elements with spherical surfaces only. The focal length is 16.9 mm.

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
| 1 | 16.847 | 4.773 | 1.734 / 51.494 | element 1 |
| 2 | -64.779 | 0.1789 | air |  |
| 3 | 12.51 | 3.42 | 1.631 / 23.416 | element 2 |
| 4 | 5.116 | 2.783 | air |  |
| 5 | 14.5 | 6.3713 | 1.622 / 53.199 | element 3 |
| 6 | -50.44 | 0.3346 | air |  |
| 7 | 18.867 | 4.39 | 1.4565 / 90.2697 | element 4 |
| 8 | -19.97 | 0.103 | air |  |
| 9 | 9.3285 | 1.497 | 1.6497 / 21.45 | element 5 |
| 10 | 5.1716 | 3.1349 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.9 | mm | 0.0676 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
