# Camera lens, 7 elements, 6.01 mm

- lens: US11808919B2/example-5
- source: US11808919B2
- example: Example 5, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.01
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system
including seven lenses of +−+−++− or +−+−−+− refractive powers". It has 7 elements with spherical
surfaces only. The focal length is 6.01 mm.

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
| 1 | 2.3405 | 0.74555 | 1.547 / 56.1 | element 1 |
| 2 | 8.72464 | 0.10851 | air |  |
| 3 | 6.7378 | 0.21 | 1.68 / 19.2 | element 2 |
| 4 | 4.04021 | 0.46098 | air |  |
| 5 | 18.53728 | 0.38427 | 1.642 / 23.9 | element 3 |
| 6 | 343.7002 | 0.34399 | air |  |
| 7 | -57.20565 | 0.27 | 1.68 / 19.2 | element 4 |
| 8 | 18.7289 | 0.38351 | air |  |
| 9 | 10.177 | 0.41037 | 1.571 / 37.4 | element 5 |
| 10 | 9.26311 | 0.53719 | air |  |
| 11 | 2.77358 | 0.67928 | 1.547 / 56.1 | element 6 |
| 12 | 13.64237 | 1.09911 | air |  |
| 13 | -10.91942 | 0.41 | 1.547 / 56.1 | element 7 |
| 14 | 3.12607 | 0.12724 | air |  |
| 15 | infinity | 0.11 | 1.519 / 64.2 |  |
| 16 | infinity | 0.72 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.01 | mm | 0.024 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
