# Camera lens, 6 elements, 100 mm, f/6.3

- lens: US6320704B1/example-2
- source: US6320704B1
- example: Example 2, in text.md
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

- Object at a distance of 341.965 from surface 1.
- Stop: 4.541 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus of
  the object at this distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.204 | 8.176 | 1.62041 / 60.3 | element 1 |
| 2 | 168.882 | 0 | air |  |
| 3 | 168.882 | 1.998 | 1.6134 / 44.3 | element 2 |
| 4 | 19.144 | 1.873 | air |  |
| 5 | 47.948 | 3.746 | 1.63854 / 55.5 | element 3 |
| 6 | 113.274 | 9.082 | air |  |
| 7 | -35.565 | 4.168 | 1.63854 / 55.5 | element 4 |
| 8 | -22.856 | 1.873 | air |  |
| 9 | -15.016 | 1.998 | 1.6134 / 44.3 | element 5 |
| 10 | -96.327 | 1.068 | air |  |
| 11 | -103.634 | 6.847 | 1.62041 / 60.3 | element 6 |
| 12 | -21.142 | 116.369173 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The patent prints the magnification, -0.37795, and no object distance. The object distance was
  calculated from it.
- Stop: the text says that it is between the third and the fourth lens.
