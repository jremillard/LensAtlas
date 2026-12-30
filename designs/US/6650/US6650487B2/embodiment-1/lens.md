# Camera lens, 6 elements, 44.44 mm

- lens: US6650487B2/embodiment-1
- source: US6650487B2
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 44.44
- f_number: not given
- half_field_deg: not given
- magnification: -0.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Color image readout lens and device
using the same". It has 6 elements with spherical surfaces only. The focal length is 44.44 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 180.282 from surface 1.
- Stop: surface 6.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.567 | 3.07 | 1.62299 / 58.2 | element 1 |
| 2 | 56.751 | 0.5 | air |  |
| 3 | 21.993 | 3.45 | 1.67003 / 47.2 | element 2 |
| 4 | -73.525 | 0.95 | 1.61293 / 37 | element 3 |
| 5 | 10.971 | 1.97 | air |  |
| 6 | infinity | 4 | air | stop |
| 7 | -8.796 | 0.97 | 1.6134 / 44.3 | element 4 |
| 8 | 53.995 | 3.94 | 1.62299 / 58.2 | element 5 |
| 9 | -12.799 | 0.25 | air |  |
| 10 | infinity | 2.68 | 1.62299 / 58.2 | element 6 |
| 11 | -28.929 | 46.1948 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 44.44 | mm | 0.178 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Object distance: calculated from the printed magnification, -0.3, like the distance of the image.
- The patent also shows the lens at the magnifications -0.62 and -0.85. For all four lenses together
  it gives F-numbers from 7.3 to 10.2 between the magnifications -0.3 and -0.85, without saying
  which belongs to which.
