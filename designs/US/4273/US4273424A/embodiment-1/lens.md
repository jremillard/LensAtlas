# Camera lens, 9 elements, 100 mm, f/4.5

- lens: US4273424A/embodiment-1
- source: US4273424A
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 4.5
- half_field_deg: 12.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Mamiya Koki Kabushiki Kaisha (Mamiya Camera Co., Ltd.) from the patent "Variable
aberration lens system". It has 9 elements with spherical surfaces only. The focal length is 100 mm
at f/4.5, with a half field of 12.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 2.25 behind surface 13, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.854 | 7.129 | 1.51633 / 64.1 | element 1 |
| 2 | infinity | 0.1 | air |  |
| 3 | 35.791 | 15.362 | 1.51633 / 64.1 | element 2 |
| 4 | 41.845 | 3.648 | air |  |
| 5 | -294.05 | 1.5 | 1.6727 / 32.1 | element 3 |
| 6 | 24.728 | 1.969 | air |  |
| 7 | 29.724 | 1.489 | 1.51633 / 64.1 | element 4 |
| 8 | 13.733 | 0.937 | air |  |
| 9 | 13.877 | 5.677 | 1.51633 / 64.1 | element 5 |
| 10 | infinity | 1 | air |  |
| 11 | infinity | 1.75 | 1.60311 / 60.7 | element 6 |
| 12 | 8 | 5.5 | 1.58913 / 61.1 | element 7 |
| 13 | 33.211 | 3.371 | air |  |
| 14 | 61.089 | 2.837 | 1.7725 / 49.6 | element 8 |
| 15 | -27.635 | 1 | 1.54072 / 47.2 | element 9 |
| 16 | -240.19 | 59.817725 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
