# Camera lens, 5 elements, 100 mm

- lens: US4929066A/embodiment-2
- source: US4929066A
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Dainippon Screen Mfg. Co., Ltd. from the patent "Telecentric image-forming optical
system for large image size". It has 5 elements with spherical surfaces only. The focal length is
100 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 4.4 | 1.593 / 67.9 | element 1 |
| 2 | -95.83 | 30 | air |  |
| 3 | -40.7 | 6.9 | 1.595 / 35.5 | element 2 |
| 4 | 75.16 | 22.8 | air |  |
| 5 | -2380 | 12.5 | 1.697 / 55.6 | element 3 |
| 6 | -33.57 | 3.9 | 1.648 / 33.8 | element 4 |
| 7 | -60.76 | 0.6 | air |  |
| 8 | 146.55 | 6.9 | 1.697 / 55.6 | element 5 |
| 9 | -463.87 | 120.376347 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
