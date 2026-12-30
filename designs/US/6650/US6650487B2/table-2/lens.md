# Camera lens, 6 elements, 44.79 mm

- lens: US6650487B2/table-2
- source: US6650487B2
- example: Table 2, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 44.79
- f_number: not given
- half_field_deg: not given
- magnification: -0.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Color image readout lens and device
using the same". It has 6 elements with spherical surfaces only. The focal length is 44.79 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 184.552 from surface 1.
- Stop: surface 6.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.925 | 2.47 | 1.618 / 63.3 | element 1 |
| 2 | 43.134 | 0.45 | air |  |
| 3 | 18.265 | 3 | 1.67003 / 47.2 | element 2 |
| 4 | -134.975 | 0.95 | 1.61293 / 37 | element 3 |
| 5 | 9.882 | 2 | air |  |
| 6 | infinity | 4.18 | air | stop |
| 7 | -8.723 | 0.97 | 1.6134 / 44.3 | element 4 |
| 8 | -44.599 | 3.34 | 1.62299 / 58.2 | element 5 |
| 9 | -13.043 | 0.25 | air |  |
| 10 | -275.756 | 2.46 | 1.618 / 63.3 | element 6 |
| 11 | -25.37 | 45.7476 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 44.79 | mm | 0.179 | printed | lens table of Table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Object distance: calculated from the printed magnification, -0.3, like the distance of the image.
- The patent also shows the lens at the magnifications -0.62 and -0.85. For all four lenses together
  it gives F-numbers from 7.3 to 10.2 between the magnifications -0.3 and -0.85, without saying
  which belongs to which.
