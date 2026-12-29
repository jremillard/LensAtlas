# Camera lens, 4 elements, 100 mm, f/5

- lens: US5900994A/table-6
- source: US5900994A
- example: Table 6, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 5
- half_field_deg: 18.7
- magnification: -0.124
- wavelength_um: 0.5461
- reading: program

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Readout lens". It has 4 elements with
spherical surfaces only. The focal length is 100 mm at f/5, with a half field of 18.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line (587.6 nm).

## System

- Object at a distance of 920.357 from surface 1.
- Stop: 1.96 behind surface 4, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 18.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus of
  the object at this distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.465 | 10.53 | 1.65142 / 53 | element 1 |
| 2 | 94.634 | 1.6 | air |  |
| 3 | -107.62 | 6.09 | 1.76168 / 27.5 | element 2 |
| 4 | 32.76 | 3.92 | air |  |
| 5 | 48.243 | 13.74 | 1.72794 / 38 | element 3 |
| 6 | -48.243 | 10.38 | air |  |
| 7 | -22.344 | 6.19 | 1.59262 / 41 | element 4 |
| 8 | -49.732 | 65.217579 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Table 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Stop: the text says that it is between the second and the third lens.
- The patent prints the magnification of the image reading, -0.124, and no object distance. The
  object distance was calculated from it.
