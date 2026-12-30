# Eyepiece, 5 elements, 16.9 mm

- lens: US11300792B2/embodiment-4
- source: US11300792B2
- example: Embodiment 4, in text.md
- type: eyepiece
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

An eyepiece by Shenzhen Nade Optical Co., Ltd from the patent "Eyepiece optical system and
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
| 1 | 17.483 | 4.596 | 1.713 / 53.868 | element 1 |
| 2 | -64.19 | 0.179 | air |  |
| 3 | 13.918 | 3.926 | 1.632 / 23.416 | element 2 |
| 4 | 5.348 | 2.103 | air |  |
| 5 | 14.05 | 6.695 | 1.668 / 41.957 | element 3 |
| 6 | -84.85 | 0.129 | air |  |
| 7 | 17.98 | 4.6285 | 1.4565 / 90.27 | element 4 |
| 8 | -15.95 | 0.0996 | air |  |
| 9 | 10.36 | 1.53 | 1.649 / 21.45 | element 5 |
| 10 | 5.307 | 3.26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.9 | mm | 0.0676 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
