# Laser scanning lens, 5 elements, 1 mm, f/23.7

- lens: US4269478A/embodiment-5
- source: US4269478A
- example: Embodiment 5, in text.md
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
- Field: image heights up to 0.555.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -0.1932 | 0.0171 | 1.63612 / 55.4 | element 1 |
| 2 | -0.1525 | 0.0191 | air |  |
| 3 | -0.1472 | 0.0163 | 1.56459 / 42.8 | element 2 |
| 4 | -4.0709 | 0.0133 | air |  |
| 5 | -2.2468 | 0.0298 | 1.61985 / 53.2 | element 3 |
| 6 | -0.5051 | 0.0008 | air |  |
| 7 | -0.7321 | 0.042 | 1.61985 / 53.2 | element 4 |
| 8 | -0.3286 | 0.0008 | air |  |
| 9 | -1.4918 | 0.0393 | 1.61985 / 53.2 | element 5 |
| 10 | -0.4171 | 1.2166 | air |  |
| 11 | infinity | 0.0135 | 1.51462 / 64.1 |  |
| 12 | infinity | -0.001631 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
