# Camera lens, 6 elements, 100 mm, f/5

- lens: US6310734B1/example-5
- source: US6310734B1
- example: Example 5, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 5
- half_field_deg: 19.9
- magnification: -0.2362
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Imaging lens and image readout
apparatus using the same". It has 6 elements with spherical surfaces only. The focal length is 100
mm at f/5, with a half field of 19.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 500.758 from surface 1.
- Stop: 3.911 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 19.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus of
  the object at this distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.586 | 7.512 | 1.65844 / 50.9 | element 1 |
| 2 | 231.065 | 0 | air |  |
| 3 | 231.065 | 1.841 | 1.59551 / 39.2 | element 2 |
| 4 | 21.401 | 2.91 | air |  |
| 5 | 57.402 | 5.387 | 1.63854 / 55.4 | element 3 |
| 6 | 130.445 | 7.822 | air |  |
| 7 | -31.474 | 3.978 | 1.63854 / 55.4 | element 4 |
| 8 | -21.936 | 1.734 | air |  |
| 9 | -16.342 | 2.099 | 1.59551 / 39.2 | element 5 |
| 10 | -114.086 | 0 | air |  |
| 11 | -114.086 | 7.002 | 1.65844 / 50.9 | element 6 |
| 12 | -23.253 | 106.069937 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The patent prints the magnification, -0.2362, and no object distance. The object distance was
  calculated from it.
- Stop: the text says that it is between the third and the fourth lens.
