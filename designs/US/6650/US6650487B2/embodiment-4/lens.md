# Camera lens, 6 elements, 43.85 mm

- lens: US6650487B2/embodiment-4
- source: US6650487B2
- example: Embodiment 4, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 43.85
- f_number: not given
- half_field_deg: not given
- magnification: -0.27
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Color image readout lens and device
using the same". It has 6 elements with spherical surfaces only. The focal length is 43.85 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 194.12 from surface 1.
- Stop: surface 6.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.456 | 2.54 | 1.64 / 60.1 | element 1 |
| 2 | 34.931 | 0.54 | air |  |
| 3 | 17.291 | 3.65 | 1.744 / 44.8 | element 2 |
| 4 | -16.151 | 0.85 | 1.65412 / 39.6 | element 3 |
| 5 | 12.168 | 1.18 | air |  |
| 6 | infinity | 3.5 | air | stop |
| 7 | -8.48 | 0.79 | 1.6131 / 44.4 | element 4 |
| 8 | 36.342 | 3.49 | 1.60311 / 60.6 | element 5 |
| 9 | -12.032 | 0.24 | air |  |
| 10 | -190.59 | 2.76 | 1.64 / 60.1 | element 6 |
| 11 | -23.889 | 48.797 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 43.85 | mm | 0.175 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Object distance: calculated from the printed magnification, -0.27, like the distance of the image.
- The patent also shows the lens at the magnifications -0.62 and -0.85. For all four lenses together
  it gives F-numbers from 7.3 to 10.2 between the magnifications -0.3 and -0.85, without saying
  which belongs to which.
