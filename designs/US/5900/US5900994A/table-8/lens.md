# Camera lens, 4 elements, 100 mm, f/5.5

- lens: US5900994A/table-8
- source: US5900994A
- example: Table 8, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 5.5
- half_field_deg: 20.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Readout lens". It has 4 elements with
spherical surfaces only. The focal length is 100 mm at f/5.5, with a half field of 20.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.721 | 9.74 | 1.65142 / 53 | element 1 |
| 2 | 89.627 | 1.89 | air |  |
| 3 | -98.735 | 5.01 | 1.76168 / 27.5 | element 2 |
| 4 | 36.629 | 4.67 | air |  |
| 5 | 51.378 | 13.65 | 1.72794 / 38 | element 3 |
| 6 | -51.378 | 12.73 | air |  |
| 7 | -21.83 | 3.06 | 1.59262 / 41 | element 4 |
| 8 | -45.58 | 52.509256 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Table 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
