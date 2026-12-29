# Projection lens, 6 elements, 1 mm, f/5

- lens: US4441792A/example-15
- source: US4441792A
- example: Example 15, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 5
- half_field_deg: 12.6
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Canon Kabushiki Kaisha from the patent "Telecentric projection lenses". It has
6 elements with spherical surfaces only. The focal length is 1 mm at f/5, with a half field of 12.6
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.4227 | 0.1398 | 1.72 / 50.2 | element 1 |
| 2 | -3.6537 | 0.1709 | air |  |
| 3 | -0.402 | 0.0714 | 1.80518 / 25.4 | element 2 |
| 4 | 0.5558 | 0.0827 | air |  |
| 5 | -0.5313 | 0.0414 | 1.76182 / 26.6 | element 3 |
| 6 | -1.0604 | 0.1282 | 1.60311 / 60.7 | element 4 |
| 7 | -0.414 | 0.1031 | air |  |
| 8 | 1.335 | 0.2223 | 1.697 / 48.5 | element 5 |
| 9 | -1.5253 | 0.0315 | air |  |
| 10 | 0.7952 | 0.1356 | 1.7725 / 49.6 | element 6 |
| 11 | 1.5874 | 0.364939 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Example 15 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
