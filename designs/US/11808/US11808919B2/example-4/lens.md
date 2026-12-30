# Camera lens, 7 elements, 6.09 mm

- lens: US11808919B2/example-4
- source: US11808919B2
- example: Example 4, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.09
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system
including seven lenses of +−+−++− or +−+−−+− refractive powers". It has 7 elements with spherical
surfaces only. The focal length is 6.09 mm.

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
| 1 | 2.30304 | 0.76509 | 1.547 / 56.1 | element 1 |
| 2 | 8.42496 | 0.0993 | air |  |
| 3 | 6.28862 | 0.21 | 1.68 / 19.2 | element 2 |
| 4 | 3.83778 | 0.46488 | air |  |
| 5 | 25.14324 | 0.39999 | 1.642 / 23.9 | element 3 |
| 6 | -272.7098 | 0.34005 | air |  |
| 7 | -82.16734 | 0.27969 | 1.68 / 19.2 | element 4 |
| 8 | 18.94624 | 0.37621 | air |  |
| 9 | 9.98619 | 0.37957 | 1.571 / 37.4 | element 5 |
| 10 | 12.1927 | 0.56739 | air |  |
| 11 | 2.96631 | 0.56695 | 1.547 / 56.1 | element 6 |
| 12 | 12.41193 | 1.15413 | air |  |
| 13 | -10.2752 | 0.41 | 1.547 / 56.1 | element 7 |
| 14 | 2.94704 | 0.10675 | air |  |
| 15 | infinity | 0.11 | 1.519 / 64.2 |  |
| 16 | infinity | 0.72 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.09 | mm | 0.0244 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
