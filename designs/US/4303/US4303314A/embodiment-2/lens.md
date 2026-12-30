# Camera lens, 4 elements, 100 mm, f/2.8

- lens: US4303314A/embodiment-2
- source: US4303314A
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 12
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nippon Kogaku K.K. from the patent "Compact telephoto lens". It has 4 elements with
spherical surfaces only. The focal length is 100 mm at f/2.8, with a half field of 12 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41 | 5 | 1.61272 / 58.6 | element 1 |
| 2 | 298.19 | 0.95 | air |  |
| 3 | 29.692 | 9.5 | 1.61272 / 58.6 | element 2 |
| 4 | 70 | 2.1 | air |  |
| 5 | 147.466 | 4.8 | 1.72825 / 28.3 | element 3 |
| 6 | 20 | 27.8 | air |  |
| 7 | 65.73 | 2.5 | 1.74077 / 27.7 | element 4 |
| 8 | 181.204 | 40.64843 | air | to the image |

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
