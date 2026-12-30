# Camera lens, 7 elements, 6.14 mm

- lens: US11808919B2/example-3
- source: US11808919B2
- example: Example 3, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.14
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system
including seven lenses of +−+−++− or +−+−−+− refractive powers". It has 7 elements with spherical
surfaces only. The focal length is 6.14 mm.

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
| 1 | 2.29153 | 0.77274 | 1.547 / 56.1 | element 1 |
| 2 | 8.23456 | 0.10919 | air |  |
| 3 | 6.40025 | 0.21 | 1.68 / 19.2 | element 2 |
| 4 | 3.81715 | 0.45841 | air |  |
| 5 | 21.37334 | 0.41688 | 1.642 / 23.9 | element 3 |
| 6 | -850.29506 | 0.32297 | air |  |
| 7 | -71.39633 | 0.289 | 1.68 / 19.2 | element 4 |
| 8 | 19.34188 | 0.3523 | air |  |
| 9 | 9.74308 | 0.37428 | 1.571 / 37.4 | element 5 |
| 10 | 13.72711 | 0.57535 | air |  |
| 11 | 3.08993 | 0.49707 | 1.547 / 56.1 | element 6 |
| 12 | 11.16346 | 1.23182 | air |  |
| 13 | -9.63838 | 0.41 | 1.547 / 56.1 | element 7 |
| 14 | 3.13516 | 0.1 | air |  |
| 15 | infinity | 0.11 | 1.519 / 64.2 |  |
| 16 | infinity | 0.72 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.14 | mm | 0.0246 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
