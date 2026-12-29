# Camera lens, 3 elements, 100 mm, f/5.5

- lens: US6018410A/table-9
- source: US6018410A
- example: Table 9, in text.md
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

- Object at a distance of 1153.7 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 18.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus of
  the object at this distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.874 | 11.877 | 1.7725 / 49.6 | element 1 |
| 2 | 45.406 | 2.011 | air |  |
| 3 | -86.801 | 2.413 | 1.68893 / 31.2 | element 2 |
| 4 | 30.421 | 2.923 | air |  |
| 5 | 61.789 | 7.962 | 1.80325 / 46.7 | element 3 |
| 6 | -61.789 | 91.496908 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Table 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The patent prints the magnification, -0.09449, and no object distance. The object distance was
  calculated from it.
