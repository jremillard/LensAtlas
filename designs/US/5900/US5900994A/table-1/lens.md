# Camera lens, 4 elements, 100 mm, f/4

- lens: US5900994A/table-1
- source: US5900994A
- example: Table 1, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 4
- half_field_deg: 18
- magnification: -0.11
- wavelength_um: 0.5461
- reading: program

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Readout lens". It has 4 elements with
spherical surfaces only. The focal length is 100 mm at f/4, with a half field of 18 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line (587.6 nm).

## System

- Object at a distance of 1017.69 from surface 1.
- Stop: 2.335 behind surface 4, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 18.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus of
  the object at this distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.231 | 10.28 | 1.77621 / 49.6 | element 1 |
| 2 | 89.234 | 2.03 | air |  |
| 3 | -101.19 | 6.18 | 1.76168 / 27.5 | element 2 |
| 4 | 37.354 | 4.67 | air |  |
| 5 | 64.425 | 12.33 | 1.80983 / 39.6 | element 3 |
| 6 | -64.425 | 25.6 | air |  |
| 7 | -28.332 | 5.52 | 1.63004 / 35.6 | element 4 |
| 8 | -44.558 | 54.817411 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Stop: the text says that it is between the second and the third lens.
- The patent prints the magnification of the image reading, -0.11, and no object distance. The
  object distance was calculated from it.
