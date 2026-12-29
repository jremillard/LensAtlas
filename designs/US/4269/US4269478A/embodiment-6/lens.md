# Laser scanning lens, 5 elements, 1 mm, f/29.15

- lens: US4269478A/embodiment-6
- source: US4269478A
- example: Embodiment 6, in text.md
- type: laser scanning lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 29.15
- half_field_deg: not given
- wavelength_um: 0.5145
- reading: program

## Description

A laser scanning lens by Olympus Optical Co., Ltd. from the patent "Constant-speed scanning lens
system". It has 5 elements with spherical surfaces only. The focal length is 1 mm at f/29.15.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The index is at 0.5145 um. The Abbe number is that of the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 0.555.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -0.2104 | 0.02 | 1.64488 / 60.1 | element 1 |
| 2 | -0.1608 | 0.0184 | air |  |
| 3 | -0.1498 | 0.0195 | 1.57343 / 42.8 | element 2 |
| 4 | 7.7024 | 0.0154 | air |  |
| 5 | -4.4646 | 0.0274 | 1.62791 / 58.2 | element 3 |
| 6 | -0.5157 | 0.0022 | air |  |
| 7 | -1.1407 | 0.0362 | 1.62791 / 58.2 | element 4 |
| 8 | -0.356 | 0.0022 | air |  |
| 9 | -0.8187 | 0.035 | 1.62791 / 58.2 | element 5 |
| 10 | -0.3713 | 1.2153 | air |  |
| 11 | infinity | 0.0135 | 1.52002 / 64.1 |  |
| 12 | infinity | 0.000224 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
