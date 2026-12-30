# Telephoto lens, 10 elements, 195 mm, f/1.85

- lens: US4852984A/example-13
- source: US4852984A
- example: Example 13, in text.md
- type: telephoto lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 195
- f_number: 1.85
- half_field_deg: 6.35
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Telephoto lens of large aperture ratio".
It has 10 elements with spherical surfaces only. The focal length is 195 mm at f/1.85, with a half
field of 6.35 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6.35 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 91.47 | 19 | 1.43387 / 95.1 | element 1 |
| 2 | 1341.81 | 0.3 | air |  |
| 3 | 112.65 | 14 | 1.43387 / 95.1 | element 2 |
| 4 | 1069.51 | 0.3 | air |  |
| 5 | 76.05 | 13.5 | 1.497 / 81.6 | element 3 |
| 6 | 336.53 | 3.3 | air |  |
| 7 | 21408.78 | 5 | 1.72047 / 34.7 | element 4 |
| 8 | 97.23 | 7 | air |  |
| 9 | 41.56 | 5 | 1.55963 / 61.2 | element 5 |
| 10 | 33.47 | 18 | air |  |
| 11 | -688.87 | 7 | 1.80518 / 25.4 | element 6 |
| 12 | -96.14 | 3 | 1.6134 / 43.8 | element 7 |
| 13 | 58.8 | 24.7 | air |  |
| 14 | -38.22 | 2.5 | 1.57041 / 48.1 | element 8 |
| 15 | -572.13 | 8 | 1.618 / 63.4 | element 9 |
| 16 | -46.35 | 0.15 | air |  |
| 17 | 111.62 | 7 | 1.618 / 63.4 | element 10 |
| 18 | -194.22 | 70.458269 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 195 | mm | 0.78 | printed | lens table of Example 13 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
