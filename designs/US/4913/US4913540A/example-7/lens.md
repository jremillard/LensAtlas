# Projection lens, 7 elements, 100 mm, f/7

- lens: US4913540A/example-7
- source: US4913540A
- example: Example 7, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 7
- half_field_deg: 26
- magnification: -0.057
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Telecentric projection
lens system". It has 7 elements with spherical surfaces only. The focal length is 100 mm at f/7,
with a half field of 26 degrees. It is used at a magnification of -0.057.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 1755.746 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 26.0 degrees.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 286.182 | 2.5 | 1.80518 / 25.4 | element 1 |
| 2 | -212.218 | 31.19 | air |  |
| 3 | -66.293 | 2.5 | 1.76182 / 26.6 | element 2 |
| 4 | 328.434 | 9.65 | air |  |
| 5 | -37.943 | 3.12 | 1.80518 / 25.4 | element 3 |
| 6 | -83.677 | 15.41 | 1.713 / 58.8 | element 4 |
| 7 | -46.176 | 0.62 | air |  |
| 8 | -321.392 | 17.59 | 1.51633 / 64.1 | element 5 |
| 9 | -69.304 | 0.62 | air |  |
| 10 | 909.84 | 16.38 | 1.51633 / 64.1 | element 6 |
| 11 | -140.089 | 0.62 | air |  |
| 12 | 159.967 | 14 | 1.51633 / 64.1 | element 7 |
| 13 | 1264.198 | 106.6499 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The patent prints the magnification -0.057 but no object distance. The object distance and the
  last thickness are calculated from it.
