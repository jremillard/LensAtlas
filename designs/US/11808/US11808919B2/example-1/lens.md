# Camera lens, 7 elements, 6.17 mm

- lens: US11808919B2/example-1
- source: US11808919B2
- example: Example 1, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.17
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system
including seven lenses of +−+−++− or +−+−−+− refractive powers". It has 7 elements with spherical
surfaces only. The focal length is 6.17 mm.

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
| 1 | 2.29841 | 0.76239 | 1.547 / 56.1 | element 1 |
| 2 | 8.22112 | 0.11438 | air |  |
| 3 | 6.38617 | 0.21051 | 1.68 / 19.2 | element 2 |
| 4 | 3.81806 | 0.46482 | air |  |
| 5 | 25.87199 | 0.43025 | 1.642 / 23.9 | element 3 |
| 6 | -96.68416 | 0.30698 | air |  |
| 7 | -65.14354 | 0.2755 | 1.68 / 19.2 | element 4 |
| 8 | 19.20686 | 0.34914 | air |  |
| 9 | 9.76229 | 0.37269 | 1.571 / 37.4 | element 5 |
| 10 | 15.69514 | 0.59161 | air |  |
| 11 | 3.17056 | 0.46896 | 1.547 / 56.1 | element 6 |
| 12 | 10.95091 | 1.26839 | air |  |
| 13 | -9.64588 | 0.411 | 1.547 / 56.1 | element 7 |
| 14 | 3.17913 | 0.10832 | air |  |
| 15 | infinity | 0.11 | 1.519 / 64.2 |  |
| 16 | infinity | 0.72206 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.17 | mm | 0.0247 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
