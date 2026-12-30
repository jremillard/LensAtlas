# Camera lens, 7 elements, 51.5 mm, f/2.8

- lens: US4786153A/embodiment-6
- source: US4786153A
- example: Embodiment 6, in text.md
- type: camera lens
- elements: 7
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
has 7 elements with spherical surfaces only. The focal length is 51.5 mm at f/2.8, with a half field
of 22.75 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 4.302 behind surface 6, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.75 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.5017 | 3.6069 | 1.72916 / 54.68 | element 1 |
| 2 | 1165.0549 | 0.135 | air |  |
| 3 | 18.9963 | 3.1449 | 1.7725 / 49.66 | element 2 |
| 4 | 29.6782 | 1.4 | air |  |
| 5 | 90.0652 | 1.7 | 1.65016 / 39.39 | element 3 |
| 6 | 12.8155 | 8.302 | air |  |
| 7 | -11.5012 | 1.85 | 1.80518 / 25.43 | element 4 |
| 8 | -14.3165 | 0.15 | air |  |
| 9 | 62.8013 | 4 | 1.72916 / 54.68 | element 5 |
| 10 | -24.7292 | 0.6 | air |  |
| 11 | -118.5352 | 1.4 | 1.58144 / 40.75 | element 6 |
| 12 | 31.9202 | 1.6 | air |  |
| 13 | -392.9991 | 3.144 | 1.58913 / 60.97 | element 7 |
| 14 | -37.28 | 38.500398 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.5 | mm | 0.206 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The space after surface 6, 10 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
