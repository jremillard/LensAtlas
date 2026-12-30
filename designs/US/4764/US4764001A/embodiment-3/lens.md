# Endoscope objective, 6 elements, 1 mm

- lens: US4764001A/embodiment-3
- source: US4764001A
- example: Embodiment 3, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Retrofocus-type objective for
an endoscope". It has 6 elements with spherical surfaces only. The focal length is 1 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 3.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.6957 | 0.1989 | 1.51633 / 64.15 | element 1 |
| 2 | 0.3701 | 0.4676 | air |  |
| 3 | infinity | 0.1272 | air | stop |
| 4 | -1.4476 | 0.3888 | 1.51633 / 64.15 | element 2 |
| 5 | -0.6918 | 0.1708 | air |  |
| 6 | 3.2891 | 0.6936 | 1.51633 / 64.15 | element 3 |
| 7 | -2.0554 | 0.4029 | air |  |
| 8 | 1.5486 | 1.2372 | 1.51633 / 64.15 | element 4 |
| 9 | -1.0511 | 0.3899 | 1.84666 / 23.78 | element 5 |
| 10 | 19.7115 | 0.7667 | air |  |
| 11 | 3.7001 | 0.6818 | 1.51633 / 64.15 | element 6 |
| 12 | infinity | -0.643575 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
