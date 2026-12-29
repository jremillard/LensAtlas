# Camera lens, 3 elements, 100 mm, f/5.5

- lens: US6018410A/table-7
- source: US6018410A
- example: Table 7, in text.md
- type: camera lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 5.5
- half_field_deg: 18.8
- magnification: -0.09449
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Image readout imaging lens and image
readout apparatus". It has 3 elements with spherical surfaces only. The focal length is 100 mm at
f/5.5, with a half field of 18.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 1153.78 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 18.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus of
  the object at this distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.132 | 11.352 | 1.7725 / 49.6 | element 1 |
| 2 | 43.582 | 2.009 | air |  |
| 3 | -88.536 | 2.411 | 1.68893 / 31.2 | element 2 |
| 4 | 29.825 | 2.921 | air |  |
| 5 | 61.317 | 7.49 | 1.80325 / 46.7 | element 3 |
| 6 | -61.317 | 91.901750 | air | to the image |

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
- The patent prints the magnification, -0.09449, and no object distance. The object distance was
  calculated from it.
