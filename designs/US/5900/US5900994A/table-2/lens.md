# Camera lens, 4 elements, 100 mm, f/3.5

- lens: US5900994A/table-2
- source: US5900994A
- example: Table 2, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 3.5
- half_field_deg: 16.6
- magnification: -0.11
- wavelength_um: 0.5461
- reading: program

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Readout lens". It has 4 elements with
spherical surfaces only. The focal length is 100 mm at f/3.5, with a half field of 16.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line (587.6 nm).

## System

- Object at a distance of 1022.89 from surface 1.
- Stop: 3.065 behind surface 4, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 16.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus of
  the object at this distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.897 | 7.84 | 1.77621 / 49.6 | element 1 |
| 2 | 107.7 | 2.43 | air |  |
| 3 | -100.16 | 5.34 | 1.76168 / 27.5 | element 2 |
| 4 | 41.345 | 6.13 | air |  |
| 5 | 67.864 | 14.99 | 1.80922 / 39.6 | element 3 |
| 6 | -67.864 | 28.35 | air |  |
| 7 | -28.031 | 3.24 | 1.63004 / 35.6 | element 4 |
| 8 | -48.082 | 53.759517 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Stop: the text says that it is between the second and the third lens.
- The patent prints the magnification of the image reading, -0.11, and no object distance. The
  object distance was calculated from it.
