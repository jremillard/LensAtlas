# Camera lens, 8 elements, 100.25 mm, f/4

- lens: US4293197A/example-4
- source: US4293197A
- example: Example 4, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100.25
- f_number: 4
- half_field_deg: 4.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Telephoto lens with small
telephoto ratio". It has 8 elements with spherical surfaces only. The focal length is 100.25 mm at
f/4, with a half field of 4.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 4.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.638 | 3.94 | 1.497 / 81.3 | element 1 |
| 2 | -489.625 | 0.03 | air |  |
| 3 | 23.812 | 3.18 | 1.497 / 81.3 | element 2 |
| 4 | 98.143 | 1.69 | air |  |
| 5 | -1647.706 | 1.44 | 1.8061 / 40.9 | element 3 |
| 6 | 24.546 | 0.03 | air |  |
| 7 | 14.079 | 4.1 | 1.497 / 81.3 | element 4 |
| 8 | 43.692 | 15.25 | air |  |
| 9 | -14.68 | 1.2 | 1.79952 / 42.2 | element 5 |
| 10 | 5.635 | 0 | air |  |
| 11 | 5.635 | 2.3 | 1.5927 / 35.3 | element 6 |
| 12 | -25.015 | 9.74 | air |  |
| 13 | -9.497 | 0.69 | 1.883 / 40.8 | element 7 |
| 14 | -20.143 | 0 | air |  |
| 15 | -20.143 | 2.8 | 1.69895 / 30.1 | element 8 |
| 16 | -9.089 | 13.650381 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100.25 | mm | 0.401 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
