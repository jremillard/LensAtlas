# Camera lens, 5 elements, 16 mm, f/10.67

- lens: US12270975B2/example-3
- source: US12270975B2
- example: Example 3, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16
- f_number: 10.67
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by SONY GROUP CORPORATION from the patent "Imaging optical system and imaging
apparatus". It has 5 elements with spherical surfaces only. The focal length is 16 mm at f/10.67.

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
| 1 | infinity | 0.02 | air |  |
| 2 | infinity | 1.1 | 1.5168 / 64.1664 |  |
| 3 | infinity | 0.5 | air |  |
| 4 | 5.766 | 2.948 | 1.72916 / 54.6727 | element 1 |
| 5 | -10.279 | 0.444 | air |  |
| 6 | -6.207 | 0.7 | 1.64769 / 33.84 | element 2 |
| 7 | 5.158 | 4.036 | air |  |
| 8 | 31.485 | 1.906 | 1.83481 / 42.7208 | element 3 |
| 9 | -12.249 | 3.022 | air |  |
| 10 | -5.5 | 0.6 | 1.62004 / 36.3 | element 4 |
| 11 | -64.086 | 0.3 | air |  |
| 12 | -38.253 | 1.591 | 1.72916 / 54.6727 | element 5 |
| 13 | -7.424 | 1 | air |  |
| 14 | infinity | 0.5 | 1.5168 / 64.1973 |  |
| 15 | infinity | 1 | air |  |
| 16 | infinity | 0.5 | 1.5168 / 64.1973 |  |
| 17 | infinity | 0.746 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16 | mm | 0.064 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
