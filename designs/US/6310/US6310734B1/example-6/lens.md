# Camera lens, 6 elements, 100 mm, f/6.3

- lens: US6310734B1/example-6
- source: US6310734B1
- example: Example 6, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 6.3
- half_field_deg: 21
- magnification: -0.378
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Imaging lens and image readout
apparatus using the same". It has 6 elements with spherical surfaces only. The focal length is 100
mm at f/6.3, with a half field of 21 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 339.902 from surface 1.
- Stop: 4.7095 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 21.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus of
  the object at this distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.876 | 7.535 | 1.62041 / 60.3 | element 1 |
| 2 | 286.9 | 0 | air |  |
| 3 | 286.9 | 2.009 | 1.6134 / 43.8 | element 2 |
| 4 | 22.401 | 2.135 | air |  |
| 5 | 68.714 | 4.785 | 1.7725 / 49.6 | element 3 |
| 6 | 194.535 | 9.419 | air |  |
| 7 | -32.327 | 4.785 | 1.7725 / 49.6 | element 4 |
| 8 | -23.519 | 2.135 | air |  |
| 9 | -15.978 | 2.009 | 1.6134 / 43.8 | element 5 |
| 10 | -171.741 | 0 | air |  |
| 11 | -171.741 | 7.535 | 1.62041 / 60.3 | element 6 |
| 12 | -22.013 | 119.483822 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The patent prints the magnification, -0.378, and no object distance. The object distance was
  calculated from it.
- Stop: the text says that it is between the third and the fourth lens.
