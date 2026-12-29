# Camera lens, 4 elements, 100 mm, f/4.5

- lens: US5936783A/table-3
- source: US5936783A
- example: Table 3, in text.md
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

- Object at a distance of 879.186 from surface 1.
- Stop: 1.803 behind surface 4, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus of
  the object at this distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.561 | 16.048 | 1.62041 / 60.3 | element 1 |
| 2 | 105.271 | 1.09 | air |  |
| 3 | -91.422 | 2.885 | 1.69895 / 30 | element 2 |
| 4 | 44.882 | 3.606 | air |  |
| 5 | 61.612 | 17.465 | 1.79952 / 42.2 | element 3 |
| 6 | -61.612 | 12.914 | air |  |
| 7 | -23.321 | 9.466 | 1.72342 / 38 | element 4 |
| 8 | -41.948 | 60.223653 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Stop: the text says that it is between the second and the third lens.
- The patent prints the magnification, -0.12992, and no object distance. The object distance was
  calculated from it.
