# Camera lens, 5 elements, 5.7 mm, f/3.2

- lens: US5963381A/table-3
- source: US5963381A
- example: Table 3, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 5.7
- f_number: 3.2
- half_field_deg: 29
- magnification: -0.00356
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Photographic lens for electronic
still camera". It has 5 elements with spherical surfaces only. The focal length is 5.7 mm at f/3.2,
with a half field of 29 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 1599.89 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus of
  the object at this distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.655 | 0.7 | 1.59143 / 60.9 | element 1 |
| 2 | 3.436 | 0.88 | air |  |
| 3 | -30.27 | 2.13 | 1.80401 / 42 | element 2 |
| 4 | -6.428 | 4.06 | air |  |
| 5 | 29.858 | 2 | 1.71615 / 53.9 | element 3 |
| 6 | -7.06 | 0.17 | air |  |
| 7 | 33.334 | 0.7 | 1.85503 / 23.8 | element 4 |
| 8 | 5.579 | 0.29 | air |  |
| 9 | 10.655 | 2.47 | 1.71615 / 53.9 | element 5 |
| 10 | -9.174 | 4.16 | air |  |
| 11 | infinity | 4.15 | 1.51872 / 64 |  |
| 12 | infinity | -0.003736 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.7 | mm | 0.051 | printed | lens table of Table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The patent prints the magnification, -0.00356, and no object distance. The object distance was
  calculated from it.
- Index: the patent says that the index is at the d line, but all 5 materials are known glasses or
  plastics that have this index at the e line (546.1 nm), and none fits the d line. For example,
  1.51872 is the glass or plastic with 1.51680 at the d line. So the line named in the patent is
  probably wrong. It is kept here as printed.
