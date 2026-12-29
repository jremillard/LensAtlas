# Reproduction lens, 6 elements, 43 mm, f/3

- lens: US5311364A/example-18
- source: US5311364A
- example: Example 18, in text.md
- type: reproduction lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 43
- f_number: 3
- half_field_deg: 20
- wavelength_um: 0.5876
- reading: program

## Description

A reproduction lens by Ricoh Company, Ltd. from the patent "Reading lens for scanner". It has 6
elements with spherical surfaces only. The focal length is 43 mm at f/3, with a half field of 20
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.501 | 6.805 | 1.816 / 46.6 | element 1 |
| 2 | 123.7 | 2.048 | 1.83165 / 24.3 | element 2 |
| 3 | 36.527 | 0.1 | air |  |
| 4 | 14.036 | 2.647 | 1.847 / 23.9 | element 3 |
| 5 | 10.224 | 9.999 | air |  |
| 6 | -9.439 | 2.054 | 1.847 / 23.9 | element 4 |
| 7 | -12.528 | 0.1 | air |  |
| 8 | -91.053 | 2.306 | 1.82348 / 24.53 | element 5 |
| 9 | 125.946 | 5.603 | 1.82035 / 45.63 | element 6 |
| 10 | -20.382 | 28.342 | air |  |
| 11 | infinity | 0.7 | 1.51633 / 64.15 |  |
| 12 | infinity | -3.620612 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 43 | mm | 0.172 | printed | lens table of Example 18 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
