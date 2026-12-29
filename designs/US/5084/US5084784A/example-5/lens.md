# Reproduction lens, 3 elements, 100 mm, f/8

- lens: US5084784A/example-5
- source: US5084784A
- example: Example 5, in text.md
- type: reproduction lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 8
- half_field_deg: 22.9
- wavelength_um: 0.5876
- reading: program

## Description

A reproduction lens by Asahi Kogaku Kogyo K.K. from the patent "Copying lens system". It has 3
elements with spherical surfaces only. The focal length is 100 mm at f/8, with a half field of 22.9
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.714 | 7.849 | 1.51633 / 64.1 | element 1 |
| 2 | 36.411 | 2.446 | air |  |
| 3 | -22.745 | 0.667 | 1.60717 / 40.3 | element 2 |
| 4 | 34.745 | 1.267 | air |  |
| 5 | 62.626 | 2.437 | 1.72916 / 54.7 | element 3 |
| 6 | -23.848 | 93.339981 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
