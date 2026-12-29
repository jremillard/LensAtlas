# Camera lens, 6 elements, 100 mm, f/6

- lens: US6310734B1/example-1
- source: US6310734B1
- example: Example 1, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 6
- half_field_deg: 19.7
- magnification: -0.1654
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Imaging lens and image readout
apparatus using the same". It has 6 elements with spherical surfaces only. The focal length is 100
mm at f/6, with a half field of 19.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 679.645 from surface 1.
- Stop: 4.2155 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 19.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus of
  the object at this distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.667 | 8.15 | 1.65844 / 50.8 | element 1 |
| 2 | 2173.443 | 0 | air |  |
| 3 | 2173.443 | 2.857 | 1.59551 / 39.2 | element 2 |
| 4 | 23.555 | 2.178 | air |  |
| 5 | 71.136 | 4.707 | 1.63854 / 55.5 | element 3 |
| 6 | 229.063 | 8.431 | air |  |
| 7 | -33.162 | 5.222 | 1.63854 / 55.5 | element 4 |
| 8 | -22.556 | 1.827 | air |  |
| 9 | -16.855 | 2.763 | 1.59551 / 39.2 | element 5 |
| 10 | -180.225 | 0 | air |  |
| 11 | -180.225 | 7.845 | 1.65844 / 50.8 | element 6 |
| 12 | -25.101 | 97.093851 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The patent prints the magnification, -0.1654, and no object distance. The object distance was
  calculated from it.
- Stop: the text says that it is between the third and the fourth lens.
