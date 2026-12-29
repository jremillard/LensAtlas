# Projection lens, 5 elements, 1 mm

- lens: US4441792A/example-8
- source: US4441792A
- example: Example 8, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: not given
- half_field_deg: 12.6
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Canon Kabushiki Kaisha from the patent "Telecentric projection lenses". It has
5 elements with spherical surfaces only. The focal length is 1 mm, with a half field of 12.6
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 12.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.3482 | 0.1182 | 1.72 / 50.2 | element 1 |
| 2 | -4.0406 | 0.1449 | air |  |
| 3 | -0.3748 | 0.0764 | 1.80518 / 25.4 | element 2 |
| 4 | 0.3816 | 0.1265 | air |  |
| 5 | 1.7347 | 0.2061 | 1.697 / 48.5 | element 3 |
| 6 | -0.4603 | 0.1757 | 1.72825 / 28.5 | element 4 |
| 7 | -0.7049 | 0.0618 | air |  |
| 8 | 0.8119 | 0.1439 | 1.7725 / 49.6 | element 5 |
| 9 | 8.081 | 0.314973 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
