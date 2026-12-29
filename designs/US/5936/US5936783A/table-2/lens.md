# Camera lens, 4 elements, 100 mm, f/4.5

- lens: US5936783A/table-2
- source: US5936783A
- example: Table 2, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 4.5
- half_field_deg: 24.1
- magnification: -0.12992
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Image readout lens and image readout
apparatus using the same". It has 4 elements with spherical surfaces only. The focal length is 100
mm at f/4.5, with a half field of 24.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 879.039 from surface 1.
- Stop: 1.81 behind surface 4, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus of
  the object at this distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.872 | 15.718 | 1.63854 / 55.4 | element 1 |
| 2 | 105.431 | 1.436 | air |  |
| 3 | -96.081 | 2.885 | 1.72825 / 28.5 | element 2 |
| 4 | 44.096 | 3.62 | air |  |
| 5 | 60.798 | 17.64 | 1.79952 / 42.2 | element 3 |
| 6 | -60.798 | 12.98 | air |  |
| 7 | -23.573 | 9.466 | 1.70154 / 41.2 | element 4 |
| 8 | -42.93 | 59.955867 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Stop: the text says that it is between the second and the third lens.
- The patent prints the magnification, -0.12992, and no object distance. The object distance was
  calculated from it.
