# Camera lens, 4 elements, 100 mm, f/4.5

- lens: US5936783A/table-1
- source: US5936783A
- example: Table 1, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 4.5
- half_field_deg: 24.2
- magnification: -0.12992
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Image readout lens and image readout
apparatus using the same". It has 4 elements with spherical surfaces only. The focal length is 100
mm at f/4.5, with a half field of 24.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 883.404 from surface 1.
- Stop: 2.3545 behind surface 4, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus of
  the object at this distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.007 | 12.676 | 1.63854 / 55.5 | element 1 |
| 2 | 141.363 | 1.38 | air |  |
| 3 | -103.013 | 2.889 | 1.68893 / 31.2 | element 2 |
| 4 | 35.339 | 4.709 | air |  |
| 5 | 51.746 | 17.79 | 1.67003 / 47.2 | element 3 |
| 6 | -51.746 | 12.228 | air |  |
| 7 | -23.134 | 9.48 | 1.53172 / 48.9 | element 4 |
| 8 | -56.263 | 59.604924 | air | to the image |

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
- The patent prints the magnification, -0.12992, and no object distance. The object distance was
  calculated from it.
