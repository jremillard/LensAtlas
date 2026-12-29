# Camera lens, 9 elements, 1 mm, f/2.8

- lens: US4158482A/embodiment-3
- source: US4158482A
- example: Third embodiment (Table III), in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.8
- half_field_deg: 42
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Inverted telephoto type super-wide
angle lens". It has 9 elements with spherical surfaces only. The focal length is 1 mm at f/2.8, with
a half field of 42 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.47995 | 0.06 | 1.6228 / 56.9 | element 1 |
| 2 | 0.68227 | 0.28 | air |  |
| 3 | 13.74382 | 0.13 | 1.51823 / 59 | element 2 |
| 4 | -3.48141 | 0.01 | air |  |
| 5 | 1.20831 | 0.04 | 1.62299 / 58.1 | element 3 |
| 6 | 0.49574 | 0.23 | air |  |
| 7 | infinity | 0.05 | 1.70154 / 41.1 | element 4 |
| 8 | 0.91224 | 0.15 | 1.69895 / 30.1 | element 5 |
| 9 | -4.46428 | 0.01 | air |  |
| 10 | 1.17536 | 0.5 | 1.6779 / 55.5 | element 6 |
| 11 | -0.90868 | 0.134 | air |  |
| 12 | -0.83132 | 0.15 | 1.76182 / 26.5 | element 7 |
| 13 | 1.49009 | 0.0625 | air |  |
| 14 | -1.67112 | 0.0963 | 1.62041 / 60.3 | element 8 |
| 15 | -0.73078 | 0.01 | air |  |
| 16 | 71.94245 | 0.1 | 1.62299 / 58.1 | element 9 |
| 17 | -0.91166 | 1.52779 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Third embodiment (Table III) in text.md |
| bf | paraxial focus from the last surface of the table |  | 1.528 | mm | 0.00611 | printed | lens table of Third embodiment (Table III) in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
