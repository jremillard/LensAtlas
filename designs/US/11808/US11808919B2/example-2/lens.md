# Camera lens, 7 elements, 6.14 mm

- lens: US11808919B2/example-2
- source: US11808919B2
- example: Example 2, in text.md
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
| 1 | 2.28849 | 0.7633 | 1.547 / 56.1 | element 1 |
| 2 | 8.20854 | 0.11509 | air |  |
| 3 | 6.35935 | 0.21 | 1.68 / 19.2 | element 2 |
| 4 | 3.79882 | 0.45821 | air |  |
| 5 | 26.99476 | 0.42935 | 1.642 / 23.9 | element 3 |
| 6 | -81.29169 | 0.30492 | air |  |
| 7 | -64.86509 | 0.27801 | 1.68 / 19.2 | element 4 |
| 8 | 19.19682 | 0.35142 | air |  |
| 9 | 9.71006 | 0.37424 | 1.571 / 37.4 | element 5 |
| 10 | 15.43466 | 0.59445 | air |  |
| 11 | 3.13158 | 0.48624 | 1.547 / 56.1 | element 6 |
| 12 | 10.38317 | 1.24176 | air |  |
| 13 | -9.93485 | 0.41013 | 1.547 / 56.1 | element 7 |
| 14 | 3.17888 | 0.10286 | air |  |
| 15 | infinity | 0.11 | 1.519 / 64.2 |  |
| 16 | infinity | 0.72 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.14 | mm | 0.0246 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
