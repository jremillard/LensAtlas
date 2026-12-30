# Camera lens, 8 elements, 51.5 mm, f/2.8

- lens: US4786153A/embodiment-3
- source: US4786153A
- example: Embodiment 3, in text.md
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
| 1 | 148.9792 | 2.5631 | 1.72916 / 54.68 | element 1 |
| 2 | -100.8477 | 0.135 | air |  |
| 3 | 19.6669 | 3.1449 | 1.7725 / 49.66 | element 2 |
| 4 | 46.5278 | 1.0165 | air |  |
| 5 | 370.0493 | 1.2822 | 1.58267 / 46.33 | element 3 |
| 6 | 16.1179 | 6.291 | air |  |
| 7 | -17.9561 | 2 | 1.7552 / 27.51 | element 4 |
| 8 | -359.33 | 4 | 1.7725 / 49.66 | element 5 |
| 9 | -21.1552 | 0.165 | air |  |
| 10 | 58.776 | 3.2747 | 1.7725 / 49.66 | element 6 |
| 11 | -74.8374 | 0.99 | air |  |
| 12 | -303.7594 | 1.5 | 1.51633 / 64.15 | element 7 |
| 13 | 34.8188 | 1.8245 | air |  |
| 14 | -379.9382 | 2.5841 | 1.56732 / 42.83 | element 8 |
| 15 | -57.1724 | 38.521366 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.5 | mm | 0.206 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The space after surface 6, 11 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
