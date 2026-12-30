# Camera lens, 7 elements, 1 mm, f/2

- lens: US4435049A/embodiment-1
- source: US4435049A
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Telephoto lens system". It has 7
elements with spherical surfaces only. The focal length is 1 mm at f/2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.5632 | 0.0729 | 1.6779 / 55.3 | element 1 |
| 2 | 3.1969 | 0.0079 | air |  |
| 3 | 0.4264 | 0.0533 | 1.497 / 81.6 | element 2 |
| 4 | 0.8621 | 0.0109 | air |  |
| 5 | 0.4393 | 0.0886 | 1.6516 / 58.7 | element 3 |
| 6 | 0.4915 | 0.0535 | air |  |
| 7 | 1.3747 | 0.018 | 1.7552 / 27.5 | element 4 |
| 8 | 0.2384 | 0.2332 | air |  |
| 9 | -0.3427 | 0.021 | 1.6398 / 34.5 | element 5 |
| 10 | 0.8443 | 0.082 | 1.6968 / 55.5 | element 6 |
| 11 | -0.4942 | 0.0028 | air |  |
| 12 | 1.3271 | 0.0518 | 1.7174 / 29.5 | element 7 |
| 13 | -0.7852 | 0.464131 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
