# Camera lens, 8 elements, 100 mm, f/2.8

- lens: US4772108A/example-5
- source: US4772108A
- example: Example 5, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 22.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Macro lens system". It has 8
elements with spherical surfaces only. The focal length is 100 mm at f/2.8, with a half field of
22.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 80.98 | 3.284 | 1.58913 / 61 | element 1 |
| 2 | 40.997 | 10.249 | air |  |
| 3 | 71.953 | 8.506 | 1.7859 / 44.2 | element 2 |
| 4 | -187.467 | 18.672 | air |  |
| 5 | -51.121 | 2.983 | 1.57501 / 41.5 | element 3 |
| 6 | 114.182 | 4.007 | air |  |
| 7 | -112.819 | 2.983 | 1.6668 / 33 | element 4 |
| 8 | 58.57 | 8.432 | 1.72916 / 54.7 | element 5 |
| 9 | -51.878 | 0.195 | air |  |
| 10 | 196.453 | 4.854 | 1.713 / 53.8 | element 6 |
| 11 | -95.716 | 5.585 | air |  |
| 12 | -779.226 | 3.253 | 1.83481 / 42.7 | element 7 |
| 13 | 63.289 | 21.278 | air |  |
| 14 | 119.578 | 12.849 | 1.54072 / 47.2 | element 8 |
| 15 | -98.551 | 72.148301 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
