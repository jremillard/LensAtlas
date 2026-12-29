# Camera lens, 4 elements, 100 mm, f/5

- lens: US5900994A/table-3
- source: US5900994A
- example: Table 3, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 5
- half_field_deg: 20.5
- magnification: -0.083
- wavelength_um: 0.5461
- reading: program

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Readout lens". It has 4 elements with
spherical surfaces only. The focal length is 100 mm at f/5, with a half field of 20.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line (587.6 nm).

## System

- Object at a distance of 1318.93 from surface 1.
- Stop: 2.23 behind surface 4, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus of
  the object at this distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.521 | 12.13 | 1.65142 / 53 | element 1 |
| 2 | 83.195 | 1.94 | air |  |
| 3 | -108.29 | 3.46 | 1.76168 / 27.5 | element 2 |
| 4 | 34.603 | 4.46 | air |  |
| 5 | 50.846 | 14.88 | 1.72794 / 38 | element 3 |
| 6 | -50.846 | 9.8 | air |  |
| 7 | -22.057 | 3.29 | 1.59262 / 41 | element 4 |
| 8 | -43.415 | 62.507682 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Stop: the text says that it is between the second and the third lens.
- The patent prints the magnification of the image reading, -0.083, and no object distance. The
  object distance was calculated from it.
