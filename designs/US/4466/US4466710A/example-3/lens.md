# Camera lens, 7 elements, 1 mm, f/2.8

- lens: US4466710A/example-3
- source: US4466710A
- example: Example 3, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.8
- half_field_deg: 23
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Large relative aperture objective lens". It
has 7 elements with spherical surfaces only. The focal length is 1 mm at f/2.8, with a half field of
23 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.827 | 0.0581 | 1.60311 / 60.7 | element 1 |
| 2 | -4.1272 | 0.0029 | air |  |
| 3 | 0.3508 | 0.0711 | 1.6968 / 55.5 | element 2 |
| 4 | 0.5912 | 0.0198 | air |  |
| 5 | 5.4263 | 0.0212 | 1.59551 / 39.2 | element 3 |
| 6 | 0.3022 | 0.1406 | air |  |
| 7 | -0.2784 | 0.0156 | 1.59551 / 39.2 | element 4 |
| 8 | 1627.089 | 0.056 | 1.6968 / 55.5 | element 5 |
| 9 | -0.3224 | 0.0029 | air |  |
| 10 | -5.1237 | 0.0399 | 1.7725 / 49.6 | element 6 |
| 11 | -1.0743 | 0.0685 | air |  |
| 12 | 4.0213 | 0.031 | 1.51633 / 64.1 | element 7 |
| 13 | infinity | 0.711426 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
