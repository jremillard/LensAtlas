# Reproduction lens, 4 elements, 100.04 mm, f/16

- lens: US4753522A/example-1
- source: US4753522A
- example: Example 1, in text.md
- type: reproduction lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100.04
- f_number: 16
- half_field_deg: 22
- wavelength_um: 0.5876
- reading: program

## Description

A reproduction lens by Ricoh Company, Ltd. from the patent "Plastic lens assembly for use in copying
machines". It has 4 elements with spherical surfaces only. The focal length is 100.04 mm at f/16,
with a half field of 22 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.957 | 1.574 | 1.58972 | element 1 |
| 2 | -43.498 | 0.145 | air |  |
| 3 | -34.956 | 1.539 | 1.49394 | element 2 |
| 4 | 20.787 | 3.48 | air |  |
| 5 | -20.787 | 1.539 | 1.49394 | element 3 |
| 6 | 34.956 | 0.145 | air |  |
| 7 | 43.498 | 1.574 | 1.58972 | element 4 |
| 8 | -20.957 | 95.68049 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100.04 | mm | 0.4 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
