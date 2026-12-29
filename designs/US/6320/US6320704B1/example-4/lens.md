# Camera lens, 6 elements, 100 mm, f/6.3

- lens: US6320704B1/example-4
- source: US6320704B1
- example: Example 4, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 6.3
- half_field_deg: 20.8
- magnification: -0.37795
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Image readout lens and image readout
apparatus using the same". It has 6 elements with spherical surfaces only. The focal length is 100
mm at f/6.3, with a half field of 20.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 338.063 from surface 1.
- Stop: 4.5665 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus of
  the object at this distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.607 | 8.712 | 1.5924 / 68.3 | element 1 |
| 2 | 75.478 | 0 | air |  |
| 3 | 75.478 | 3.112 | 1.54814 / 45.8 | element 2 |
| 4 | 19.839 | 1.867 | air |  |
| 5 | 58.681 | 3.734 | 1.62041 / 60.3 | element 3 |
| 6 | 160.115 | 9.133 | air |  |
| 7 | -33.645 | 4.294 | 1.62041 / 60.3 | element 4 |
| 8 | -22.065 | 1.92 | air |  |
| 9 | -15.154 | 1.991 | 1.54814 / 45.8 | element 5 |
| 10 | -68.358 | 2.489 | air |  |
| 11 | -73.909 | 7.059 | 1.5924 / 68.3 | element 6 |
| 12 | -22.345 | 115.053757 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The patent prints the magnification, -0.37795, and no object distance. The object distance was
  calculated from it.
- Stop: the text says that it is between the third and the fourth lens.
