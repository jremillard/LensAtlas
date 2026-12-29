# Camera lens, 6 elements, 100 mm, f/6.3

- lens: US6310734B1/example-3
- source: US6310734B1
- example: Example 3, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 6.3
- half_field_deg: 17.2
- magnification: -0.189
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Imaging lens and image readout
apparatus using the same". It has 6 elements with spherical surfaces only. The focal length is 100
mm at f/6.3, with a half field of 17.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 604.219 from surface 1.
- Stop: 7.444 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus of
  the object at this distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.232 | 6.11 | 1.65844 / 50.8 | element 1 |
| 2 | 101.079 | 0 | air |  |
| 3 | 101.079 | 3.101 | 1.59551 / 39.2 | element 2 |
| 4 | 17.209 | 2.112 | air |  |
| 5 | 25.564 | 3.345 | 1.63854 / 55.5 | element 3 |
| 6 | 37.146 | 14.888 | air |  |
| 7 | -47.324 | 3.266 | 1.63854 / 55.5 | element 4 |
| 8 | -27.756 | 1.74 | air |  |
| 9 | -17.528 | 3.101 | 1.59551 / 39.2 | element 5 |
| 10 | -116.615 | 0 | air |  |
| 11 | -116.615 | 6.019 | 1.65844 / 50.8 | element 6 |
| 12 | -23.603 | 95.229768 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The patent prints the magnification, -0.189, and no object distance. The object distance was
  calculated from it.
- Stop: the text says that it is between the third and the fourth lens.
