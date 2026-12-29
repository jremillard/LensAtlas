# Camera lens, 4 elements, 100 mm, f/6

- lens: US5936783A/table-5
- source: US5936783A
- example: Table 5, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 6
- half_field_deg: 23.7
- magnification: -0.18898
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Image readout lens and image readout
apparatus using the same". It has 4 elements with spherical surfaces only. The focal length is 100
mm at f/6, with a half field of 23.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 640.21 from surface 1.
- Stop: 1.8205 behind surface 4, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus of
  the object at this distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.783 | 11.951 | 1.63854 / 55.5 | element 1 |
| 2 | 102.544 | 1.039 | air |  |
| 3 | -107.4 | 2.858 | 1.69895 / 30 | element 2 |
| 4 | 33.082 | 3.641 | air |  |
| 5 | 51.842 | 16.851 | 1.70154 / 41.1 | element 3 |
| 6 | -51.842 | 10.856 | air |  |
| 7 | -22.07 | 8.562 | 1.58144 / 40.8 | element 4 |
| 8 | -45.173 | 70.200024 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Table 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Stop: the text says that it is between the second and the third lens.
- The patent prints the magnification, -0.18898, and no object distance. The object distance was
  calculated from it.
