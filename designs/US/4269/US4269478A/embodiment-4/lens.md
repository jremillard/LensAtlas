# Laser scanning lens, 5 elements, 1 mm, f/23.7

- lens: US4269478A/embodiment-4
- source: US4269478A
- example: Embodiment 4, in text.md
- type: laser scanning lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 23.7
- half_field_deg: not given
- wavelength_um: 0.6328
- reading: program

## Description

A laser scanning lens by Olympus Optical Co., Ltd. from the patent "Constant-speed scanning lens
system". It has 5 elements with spherical surfaces only. The focal length is 1 mm at f/23.7.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The index is at 0.6328 um. The Abbe number is that of the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 0.589.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -0.2023 | 0.0171 | 1.63612 / 55.4 | element 1 |
| 2 | -0.1586 | 0.0191 | air |  |
| 3 | -0.15 | 0.0163 | 1.56459 / 42.8 | element 2 |
| 4 | 78.8505 | 0.0145 | air |  |
| 5 | -3.304 | 0.0298 | 1.61985 / 53.2 | element 3 |
| 6 | -0.6149 | 0.0008 | air |  |
| 7 | -1.1101 | 0.042 | 1.61985 / 53.2 | element 4 |
| 8 | -0.3137 | 0.0008 | air |  |
| 9 | -1.1696 | 0.0393 | 1.61985 / 53.2 | element 5 |
| 10 | -0.4282 | 1.2233 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
