# Laser scanning lens, 5 elements, 1 mm

- lens: US4269478A/embodiment-3
- source: US4269478A
- example: Embodiment 3, in text.md
- type: laser scanning lens
- elements: 5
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

A laser scanning lens by Olympus Optical Co., Ltd. from the patent "Constant-speed scanning lens
system". It has 5 elements with spherical surfaces only. The focal length is 1 mm.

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
| 1 | -0.1993 | 0.0171 | 1.63612 / 55.4 | element 1 |
| 2 | -0.1565 | 0.0191 | air |  |
| 3 | -0.1488 | 0.0163 | 1.56459 / 42.8 | element 2 |
| 4 | infinity | 0.0138 | air |  |
| 5 | -3.3866 | 0.0298 | 1.61985 / 53.2 | element 3 |
| 6 | -0.5834 | 0.0008 | air |  |
| 7 | -1.015 | 0.042 | 1.61985 / 53.2 | element 4 |
| 8 | -0.3194 | 0.0008 | air |  |
| 9 | -1.1748 | 0.0393 | 1.61985 / 53.2 | element 5 |
| 10 | -0.4171 | 1.2166 | air |  |
| 11 | infinity | 0.0135 | 1.51462 / 64.1 |  |
| 12 | infinity | -0.001215 | air | to the image |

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
