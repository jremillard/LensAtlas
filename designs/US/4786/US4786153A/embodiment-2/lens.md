# Camera lens, 8 elements, 51.5 mm, f/2.83

- lens: US4786153A/embodiment-2
- source: US4786153A
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.5
- f_number: 2.83
- half_field_deg: 22.75
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Large-aperture macro lens system". It
has 8 elements with spherical surfaces only. The focal length is 51.5 mm at f/2.83, with a half
field of 22.75 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 3.6 behind surface 6, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.75 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 70.3184 | 2.5451 | 1.717 / 47.94 | element 1 |
| 2 | -153.3443 | 0.135 | air |  |
| 3 | 19.1789 | 3.15 | 1.7859 / 44.18 | element 2 |
| 4 | 34.3091 | 0.68 | air |  |
| 5 | 83.1414 | 1.299 | 1.60342 / 38.01 | element 3 |
| 6 | 15.439 | 6.9 | air |  |
| 7 | -16.4628 | 2.5017 | 1.7552 / 27.51 | element 4 |
| 8 | -155.476 | 5.0909 | 1.7725 / 49.66 | element 5 |
| 9 | -20.4045 | 0.165 | air |  |
| 10 | 48.3531 | 3.1648 | 1.713 / 53.84 | element 6 |
| 11 | -99.7993 | 0.727 | air |  |
| 12 | 153.8758 | 1.59 | 1.60729 / 59.38 | element 7 |
| 13 | 30.8977 | 1.83 | air |  |
| 14 | 171.8386 | 2.6597 | 1.60342 / 38.01 | element 8 |
| 15 | -135.5035 | 38.499686 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.5 | mm | 0.206 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The space after surface 6, 11 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
