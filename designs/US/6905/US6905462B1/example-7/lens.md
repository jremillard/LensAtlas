# Endoscope objective, 5 elements, 2.738 mm, f/8.04

- lens: US6905462B1/example-7
- source: US6905462B1
- example: Example 7, in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.738
- f_number: 8.04
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Corporation from the patent "Endoscope image pickup optical
system". It has 5 elements with spherical surfaces only. The focal length is 2.738 mm at f/8.04.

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
| 1 | infinity | 0.7 | 1.7692 / 71.79 |  |
| 2 | infinity | 0.2 | air |  |
| 3 | infinity | 0.4 | 1.883 / 40.76 | element 1 |
| 4 | 1.073 | 0.84 | air |  |
| 5 | 2.406 | 0.84 | 1.7725 / 49.6 | element 2 |
| 6 | -2.406 | 0.38 | air |  |
| 7 | infinity | 0.4 | 1.52287 / 59.89 |  |
| 8 | infinity | 0.76 | air |  |
| 9 | infinity | 0.93 | 1.51633 / 64.14 | element 3 |
| 10 | -1.073 | 0.3 | 1.84666 / 23.78 | element 4 |
| 11 | -3.127 | 2.17 | air |  |
| 12 | 5.625 | 1 | 1.883 / 40.76 | element 5 |
| 13 | infinity | 1 | 1.494 / 75 |  |
| 14 | infinity | 0.7 | 1.7682 / 71.79 |  |
| 15 | infinity | 0.5 | 1.48749 / 70.21 |  |
| 16 | infinity | -0.163753 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.738 | mm | 0.011 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
