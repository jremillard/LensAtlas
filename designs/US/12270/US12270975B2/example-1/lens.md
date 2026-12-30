# Camera lens, 6 elements, 20 mm, f/5

- lens: US12270975B2/example-1
- source: US12270975B2
- example: Example 1, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 20
- f_number: 5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by SONY GROUP CORPORATION from the patent "Imaging optical system and imaging
apparatus". It has 6 elements with spherical surfaces only. The focal length is 20 mm at f/5.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1 | air |  |
| 2 | infinity | 1.1 | 1.51872 / 64.17 |  |
| 3 | infinity | 0.5 | air |  |
| 4 | 7.554 | 1.322 | 1.7231 / 29.5 | element 1 |
| 5 | 7.165 | 2.052 | 1.62032 / 63.39 | element 2 |
| 6 | -52.637 | 2.455 | air |  |
| 7 | -8.72 | 0.683 | 1.67764 / 32.17 | element 3 |
| 8 | 7.082 | 2.704 | air |  |
| 9 | -55.883 | 0.683 | 1.67764 / 32.17 | element 4 |
| 10 | 9.502 | 2.869 | 1.83945 / 42.72 | element 5 |
| 11 | -16.791 | 3.902 | air |  |
| 12 | 22.295 | 2.014 | 1.73234 / 54.67 | element 6 |
| 13 | -42.42 | 3.121 | air |  |
| 14 | infinity | 1 | 1.51872 / 64.2 |  |
| 15 | infinity | 4.5 | air |  |
| 16 | infinity | 0.5 | 1.51872 / 64.2 |  |
| 17 | infinity | 0.894 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20 | mm | 0.08 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
