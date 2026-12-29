# Camera lens, 6 elements, 100 mm, f/6.3

- lens: US6310734B1/table-7
- source: US6310734B1
- example: Table 7, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 6.3
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Imaging lens and image readout
apparatus using the same". It has 6 elements with spherical surfaces only. The focal length is 100
mm at f/6.3.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.548 | 7.646 | 1.5924 / 68.3 | element 1 |
| 2 | 128.742 | 0 | air |  |
| 3 | 128.742 | 3.134 | 1.54814 / 45.8 | element 2 |
| 4 | 22.394 | 2.131 | air |  |
| 5 | 71.254 | 4.801 | 1.713 / 53.9 | element 3 |
| 6 | 209.833 | 9.15 | air |  |
| 7 | -32.109 | 4.801 | 1.713 / 53.9 | element 4 |
| 8 | -23.403 | 2.131 | air |  |
| 9 | -16.154 | 3.134 | 1.54814 / 45.8 | element 5 |
| 10 | -93.621 | 0 | air |  |
| 11 | -93.621 | 7.646 | 1.5924 / 68.3 | element 6 |
| 12 | -23.221 | 79.78301 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Table 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
