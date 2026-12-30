# Camera lens, 8 elements, 51.5 mm, f/2.8

- lens: US4786153A/embodiment-1
- source: US4786153A
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.5
- f_number: 2.8
- half_field_deg: 22.75
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Large-aperture macro lens system". It
has 8 elements with spherical surfaces only. The focal length is 51.5 mm at f/2.8, with a half field
of 22.75 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 3.291 behind surface 6, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.75 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 71.9126 | 2.5631 | 1.72916 / 54.68 | element 1 |
| 2 | -171.0158 | 0.135 | air |  |
| 3 | 19.7855 | 3.1449 | 1.7725 / 49.66 | element 2 |
| 4 | 34.9886 | 0.76 | air |  |
| 5 | 93.2117 | 1.2822 | 1.58267 / 46.33 | element 3 |
| 6 | 16.3528 | 6.291 | air |  |
| 7 | -18.8909 | 3.0858 | 1.7552 / 27.51 | element 4 |
| 8 | 206.0456 | 5.0491 | 1.7725 / 49.66 | element 5 |
| 9 | -23.1076 | 0.165 | air |  |
| 10 | 47.717 | 3.2747 | 1.7725 / 49.66 | element 6 |
| 11 | -139.1554 | 0.99 | air |  |
| 12 | -377.3011 | 1.5 | 1.51633 / 64.15 | element 7 |
| 13 | 31.4655 | 1.6 | air |  |
| 14 | 315.7777 | 2.6094 | 1.58267 / 46.33 | element 8 |
| 15 | -73.0544 | 38.49998 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.5 | mm | 0.206 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The space after surface 6, 11 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
