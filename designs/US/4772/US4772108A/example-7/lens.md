# Camera lens, 8 elements, 100 mm, f/2.8

- lens: US4772108A/example-7
- source: US4772108A
- example: Example 7, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 23.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Macro lens system". It has 8
elements with spherical surfaces only. The focal length is 100 mm at f/2.8, with a half field of
23.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.392 | 4.114 | 1.51118 / 51 | element 1 |
| 2 | 39.413 | 13.513 | air |  |
| 3 | 60.604 | 8.038 | 1.834 / 37.2 | element 2 |
| 4 | -207.927 | 7.486 | air |  |
| 5 | -100.197 | 9.347 | 1.57501 / 41.5 | element 3 |
| 6 | 44.565 | 5.34 | air |  |
| 7 | 84.743 | 2.925 | 1.72825 / 28.5 | element 4 |
| 8 | 32.332 | 24.146 | 1.72916 / 54.7 | element 5 |
| 9 | -63.818 | 3.709 | air |  |
| 10 | -636.676 | 2.925 | 1.762 / 40.1 | element 6 |
| 11 | 62.718 | 3.585 | air |  |
| 12 | -449.029 | 2.925 | 1.6727 / 32.1 | element 7 |
| 13 | 898.57 | 15.56 | air |  |
| 14 | 155.152 | 8.015 | 1.804 / 46.6 | element 8 |
| 15 | -120.273 | 72.147403 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
